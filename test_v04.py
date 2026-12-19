"""Recette V0.4b. Servir le dépôt sur le port 8080 ou préciser SITE."""
import json
import os
import sys
from playwright.sync_api import sync_playwright

url = os.getenv('SITE', 'http://127.0.0.1:8080/')
expected = [[11]*16, [8,8,9,9,12]+[35]*11, [4]*16, [40]*16, [4,4,4,5]+[12]*12]
sizes=[11,11,10,11,12,13,13,8,11,12]
expected.extend([[n]*16 for n in sizes])
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROME'))
    page = browser.new_page(viewport=dict(width=390,height=844), has_touch=True,
                            is_mobile=True, reduced_motion='reduce')
    page.set_default_timeout(10000)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    ev, wait, tap = page.evaluate, page.wait_for_function, page.tap
    page.goto(url)
    assert not ev('measure.open') and ev('selected===20 && limit===0')
    ev("navigator.serviceWorker.ready")
    wait('navigator.serviceWorker.controller')
    assert ev("caches.keys().then(keys=>keys.includes('dernier-bloc-v0.4b-profils-2'))")
    page.context.set_offline(True)
    page.reload()
    assert page.locator('#demo').count() == 0
    assert ev('sel.options.length===15 && D===data[1] && ids.length===35')
    tap('#atlas summary')
    wait('Array.from(document.querySelectorAll("img")).every(img=>img.naturalWidth>0)')
    tap('#atlas summary')
    assert ev('document.images.length===5')
    tap('#profiles summary')
    assert ev('profileChoice.value==="20"')
    for n in range(14,24):
        page.select_option('#profileChoice',value=str(n))
        ev('profilePhoto.decode()')
        assert ev('profilePhoto.src').endswith(f'/profils/figure-{n}.jpg')
        assert ev('profileSource.hash') == '#page='+str(69 if n<17 else 70 if n<21 else 71)
    tap('#profileNext')
    assert ev('profileChoice.value==="14"')
    tap('#profileZoom')
    assert ev('profileFrame.scrollWidth>profileFrame.clientWidth')
    tap('#profilePrev')
    assert ev('profileChoice.value==="23" && !profileFrame.classList.contains("expanded")')
    assert ev('D===data[1] && selected===20 && done.length===0')
    tap('#runProfile')
    assert ev('D.profile.figure===23 && ids.length===12 && !fragment.hidden')
    tap('#play summary')
    tap('#step')
    wait('done.length===1 && !anim')
    tap('#seePhoto')
    assert ev('profileChoice.value==="23"')
    tap('#runProfile')
    assert ev('done.length===1')
    page.select_option('#sel',index=1)
    assert 'V0.4b' in page.inner_text('header')
    assert not ev('compare.open')
    tap('#compare summary')
    rows=page.locator('#compare tbody tr')
    assert rows.count()==len(expected)
    for i,series in enumerate(expected):
        total=max(series)
        assert rows.nth(i).locator('td').all_text_contents()==[
            f'{series[0]} / {total}', f'{series.index(total)}°']
    if '--interface' in sys.argv:
        for i,n in enumerate([11,35,4,40,12]+sizes):
            page.select_option('#sel',index=i)
            assert ev('ids.length') == n
            assert ('photographique' in page.inner_text('#note')) == (i==4)
        for width in [320,390,1280]:
            page.set_viewport_size(dict(width=width,height=844))
            assert ev('document.documentElement.scrollWidth<=innerWidth')
        for _ in range(2):
            page.set_input_files('#file','exemple.json')
            wait('sel.options.length===16 && D===data[importIndex] && ids.length===11')
        assert not errors,errors
        print('Interface OK',url)
        raise SystemExit
    tap('#compare summary')
    tap('#auto')
    wait('done.length===8 && !mode')
    tap('#focus')
    state = '[done,historyAngles,zoom,center,selected,probe,limit]'
    before = ev(state)
    for panel in ('presentation', 'installation'):
        tap('#logo')
        tap(f'[data-panel="{panel}"]')
        assert ev(f'document.getElementById("{panel}").open')
        tap(f'#{panel} button')
        assert ev(state) == before
    tap('#logo')
    tap('#rubriques [aria-current]')
    assert ev('rubriques.hidden && document.activeElement===sel')
    assert ev(state) == before
    assert len(before[0]) == 8
    toggle = '#measure > summary'
    tap(toggle)
    wait('results!==undefined && results!==null')
    assert page.locator('input[type=range]:visible').count() == 1
    assert '100 %' in page.inner_text('#ratio')
    page.press('#cap','End')
    assert ev('+cap.value===15 && results[15].total===35')
    tap(toggle)
    assert ev(state) == before
    tap('#try')
    assert ev('probe===2')
    tap(toggle)
    wait('cap.value==="0"')
    page.press('#cap','ArrowRight')
    assert ev('+cap.value===1')
    tap('[data-limit="5"]')
    assert ev('+cap.value===5')
    tap('#fit')
    page.focus('#b20')
    page.keyboard.press('Enter')
    assert ev('!measure.open && selected===20')
    tap(toggle)
    tap('#distribution > summary')
    for i,series in enumerate(expected):
        page.select_option('#sel',index=i)
        wait('results && studied===D')
        assert ev('results.map(r=>r.total)') == series
        print(i,series,ev('results[5].counts'))
        if i in (1,4):
            assert ev('results[5].counts') == ({'0':31,'2':1,'4':1,'-5':2} if i==1
                                               else {'0':10,'3':1,'-4':1})
            assert ('88,6' if i==1 else '83,3') in page.inner_text('#ratio')
        else:
            assert 'à la verticale' in page.inner_text('#answer')
        for n in range(16):
            page.fill('#cap',str(n))
            assert ev('document.querySelector("#reading").textContent').startswith(
                ('À ±'+str(n) if n else 'À 0')+'°, '+str(series[n])+' ')
    for w in [320,390,768,1280]:
        page.set_viewport_size(dict(width=w,height=880))
        for size in ['100%','200%']:
            ev('s=>document.documentElement.style.fontSize=s',size)
            assert ev('document.documentElement.scrollWidth<=innerWidth'), (w,size)
            assert ev('Array.from(document.querySelectorAll("button,summary,select,input")).every(e=>!e.offsetWidth||e.offsetHeight>=44)')
        ev('document.documentElement.style.fontSize=""')
    # Interlocking rectangular steps, with or without a free third block.
    puzzle = {1:[[0,0],[4,0],[4,2],[8,2],[8,4],[4,4],[4,6],[0,6]],
              2:[[4,0],[10,0],[10,6],[4,6],[4,4],[8,4],[8,2],[4,2]]}
    for count in (0,1):
        if count:
            puzzle[3]=[[0,-2],[4,-2],[4,0],[0,0]]
        page.set_input_files('#file',dict(name='test.json',mimeType='application/json',
                                           buffer=json.dumps(puzzle).encode()))
        wait('n=>D===data[importIndex] && ids.length===n && results && studied===D',arg=2+count)
        assert ev('results.map(r=>r.total)') == [count]*16
        assert 'incomplet' in page.inner_text('#answer')
        assert ev("$('distribution').hidden") == (count==0)
        if not count:
            assert 'Aucune pierre' in page.inner_text('#ratio')
    page.set_input_files('#file','exemple.json')
    wait('ids.length===11 && results && studied===D')
    assert ev('results.every(r=>r.total===11)')
    page.set_input_files('#file',dict(name='bad.json',mimeType='application/json',buffer=b'{}'))
    wait("$('err').textContent.includes('invalide')")
    assert not errors,errors
    print('OK',url)

import asyncio
from playwright.async_api import async_playwright
src=open('full.py').read().replace('asyncio.run(main())','');ns={};exec(src,ns)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ns['ARGS'])
        for vw,vh,tag in [(844,390,'L'),(390,844,'P')]:
            pg=await (await b.new_context(viewport={'width':vw,'height':vh},has_touch=True)).new_page();e=await ns['prep'](pg)
            pg.on('pageerror',lambda x:print('PAGEERR',x))
            await pg.goto(ns['BASE']+'#debug');await pg.evaluate('localStorage.clear()');await pg.reload();await pg.wait_for_timeout(900)
            J=pg.evaluate
            print(tag,'name box',repr(await pg.input_value('#pName')),await pg.get_attribute('#pName','placeholder'));await pg.screenshot(path=f'w_{tag}1.png')
            await pg.fill('#pName','Leo');await pg.click('#w1Form button[type=submit]');await pg.wait_for_timeout(500)
            print(tag,'page',await pg.text_content('#w2Title'),'next visible',await pg.is_visible('#w2Next'),'dots',await J("[...document.querySelectorAll('.dots i')].filter(d=>d.classList.contains('on')).length"));await pg.screenshot(path=f'w_{tag}2.png')
            await pg.click('#gSeg button[data-g=b]');await pg.wait_for_timeout(500)
            print(tag,'page',await pg.text_content('#w2Title'),'rows',await J("[...document.querySelectorAll('.crow .lab')].map(x=>x.textContent)"),'hairstyles',await J("[...document.querySelectorAll('#hsSeg button')].map(x=>x.textContent)"));await pg.screenshot(path=f'w_{tag}3.png')
            await pg.click('#w2Next');await pg.wait_for_timeout(400)
            print(tag,'page',await pg.text_content('#w2Title'),'rows',await J("[...document.querySelectorAll('.crow .lab')].map(x=>x.textContent)"));await pg.screenshot(path=f'w_{tag}4.png')
            await pg.click('#wBack');await pg.wait_for_timeout(300);print(tag,'back ->',await pg.text_content('#w2Title'))
            await pg.click('#wBack');await pg.wait_for_timeout(300);print(tag,'back ->',await pg.text_content('#w2Title'))
            await pg.click('#gSeg button[data-g=g]');await pg.wait_for_timeout(300);await pg.click('#w2Next');await pg.wait_for_timeout(300);await pg.click('#w2Next');await pg.wait_for_timeout(500)
            print(tag,'world step',await pg.is_visible('#wSolo'),'look',await J("localStorage.getItem('look')"))
            await pg.click('#mapC .on');await pg.click('#wSolo');await pg.wait_for_timeout(300);await pg.click('#wzMap .hb[data-s="1"]');await pg.wait_for_timeout(2500)
            # closet opens clothes page, Done returns
            await J("document.querySelector('#closetBtn').click()");await pg.wait_for_timeout(500);print(tag,'closet',await pg.text_content('#w2Title'),'back hidden',not await pg.is_visible('#wBack'),await pg.text_content('#w2Next'))
            await pg.click('#w2Next');await pg.wait_for_timeout(500);print(tag,'after done in game',await J("__dbg.S.mode"))
            # Menu -> Me opens boy/girl page
            await J("document.querySelector('#charBtn').click()");await pg.wait_for_timeout(500);print(tag,'Me opens',await pg.text_content('#w2Title'))
            await pg.click('#wClose');await pg.wait_for_timeout(400)
            # reload: name remembered
            await pg.reload();await pg.wait_for_timeout(1000);print(tag,'name after reopen',repr(await pg.input_value('#pName')))
            print('errors',e[:3])
        await b.close()
asyncio.run(main())

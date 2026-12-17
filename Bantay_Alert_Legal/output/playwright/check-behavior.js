async (page) => {
  const results = {};
  const menu = page.getByRole('button', { name: 'Menu', exact: true });
  await menu.focus();
  await page.keyboard.press('Enter');
  results.keyboardMenuOpens = await menu.getAttribute('aria-expanded') === 'true' && await page.getByRole('navigation', { name: 'Main navigation' }).isVisible();
  await page.keyboard.press('Escape');
  results.escapeClosesMenu = await menu.getAttribute('aria-expanded') === 'false';
  results.focusReturnsToMenu = await menu.evaluate(element => element === document.activeElement);
  const contents = page.locator('.section-nav details');
  results.mobileContentsStartsCollapsed = !(await contents.getAttribute('open'));
  await contents.locator('summary').click();
  results.contentsOpens = await contents.evaluate(element => element.open);
  await page.screenshot({ path: 'output/playwright/terms-mobile-contents.png' });
  await page.setViewportSize({ width: 1440, height: 1000 });
  results.desktopContentsExpanded = await contents.evaluate(element => element.open);
  results.contrast = {};
  for (const mode of ['light', 'dark']) {
    await page.emulateMedia({ colorScheme: mode });
    results.contrast[mode] = await page.evaluate(() => {
      const rgb = color => (color.match(/[\d.]+/g) || []).map(Number);
      const luminance = color => rgb(color).slice(0, 3).map(value => {
        value /= 255;
        return value <= .04045 ? value / 12.92 : ((value + .055) / 1.055) ** 2.4;
      }).reduce((sum, value, index) => sum + value * [.2126, .7152, .0722][index], 0);
      const failures = [];
      let checked = 0;
      for (const element of document.querySelectorAll('body *')) {
        if (!element.checkVisibility() || ![...element.childNodes].some(node => node.nodeType === 3 && node.textContent.trim()) || ['SCRIPT', 'STYLE'].includes(element.tagName)) continue;
        const style = getComputedStyle(element);
        let ancestor = element;
        let background;
        while (ancestor) {
          const candidate = getComputedStyle(ancestor).backgroundColor;
          const channels = rgb(candidate);
          if (channels.length === 3 || channels[3] === 1) { background = candidate; break; }
          ancestor = ancestor.parentElement;
        }
        if (!background) continue;
        const foregroundLuminance = luminance(style.color);
        const backgroundLuminance = luminance(background);
        const ratio = (Math.max(foregroundLuminance, backgroundLuminance) + .05) / (Math.min(foregroundLuminance, backgroundLuminance) + .05);
        const large = parseFloat(style.fontSize) >= 24 || (parseFloat(style.fontSize) >= 18.66 && Number(style.fontWeight) >= 700);
        checked++;
        if (ratio < (large ? 3 : 4.5)) failures.push({ text: element.textContent.trim().slice(0, 60), ratio: Number(ratio.toFixed(2)) });
      }
      return { checked, failures };
    });
    if (mode === 'dark') await page.screenshot({ path: 'output/playwright/terms-dark.png' });
  }
  await page.emulateMedia({ media: 'print', colorScheme: 'light' });
  results.print = await page.evaluate(() => ({
    headerHidden: getComputedStyle(document.querySelector('.site-header')).display === 'none',
    sidebarHidden: getComputedStyle(document.querySelector('.document-sidebar')).display === 'none',
    footerHidden: getComputedStyle(document.querySelector('.site-footer')).display === 'none',
    titleVisible: document.querySelector('h1').checkVisibility(),
    sectionsVisible: [...document.querySelectorAll('.reading section')].filter(element => element.checkVisibility()).length,
    metadataVisible: document.querySelector('.metadata').checkVisibility()
  }));
  await page.screenshot({ path: 'output/playwright/terms-print.png' });
  await page.emulateMedia({ media: 'screen' });
  const context = await page.context().browser().newContext({ javaScriptEnabled: false, viewport: { width: 390, height: 844 } });
  const noScript = await context.newPage();
  await noScript.goto('http://127.0.0.1:8765/terms-of-service.html');
  results.withoutJavaScript = {
    navigationVisible: await noScript.getByRole('navigation', { name: 'Main navigation' }).isVisible(),
    contentsVisible: await noScript.locator('.contents-list').isVisible(),
    sections: await noScript.locator('.reading section').count()
  };
  await context.close();
  return results;
}

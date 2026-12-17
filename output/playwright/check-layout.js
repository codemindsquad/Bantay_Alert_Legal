async (page) => {
  await page.emulateMedia({ colorScheme: 'light', reducedMotion: 'reduce' });
  await page.evaluate(() => document.fonts.ready);
  const name = new URL(page.url()).pathname.split('/').pop().replace('.html', '');
  const results = [];
  for (const width of [320, 390, 768, 900, 1024, 1440]) {
    await page.setViewportSize({ width, height: 1000 });
    const layout = await page.evaluate(() => ({
      width: window.innerWidth,
      scrollWidth: document.documentElement.scrollWidth,
      headings: document.querySelectorAll('h1').length,
      loadedFont: document.fonts.check('16px Inter'),
      brokenImages: [...document.images].filter(image => !image.complete || !image.naturalWidth).map(image => image.src),
      overflow: [...document.querySelectorAll('body *')].filter(element => {
        if (!element.getClientRects().length || element.closest('svg')) return false;
        const bounds = element.getBoundingClientRect();
        return bounds.right > window.innerWidth + 1 || bounds.left < -1;
      }).map(element => element.tagName + '.' + element.className).slice(0, 12)
    }));
    results.push(layout);
    if (width === 390) await page.screenshot({ path: `output/playwright/${name}-mobile.png`, fullPage: name === 'index' });
    if (width === 1440) await page.screenshot({ path: `output/playwright/${name}-desktop.png`, fullPage: name === 'index' });
  }
  return { page: name, results };
}

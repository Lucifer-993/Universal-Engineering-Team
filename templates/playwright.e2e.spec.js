// Optional Playwright template. Install and pin @playwright/test only after project review.
const { test, expect } = require('@playwright/test');

test('primary web workflow remains usable', async ({ page }) => {
  await page.goto(process.env.APP_URL || 'http://127.0.0.1');
  await expect(page.locator('body')).toBeVisible();

  const failedRequests = [];
  page.on('response', response => {
    if (response.status() >= 400) failedRequests.push(`${response.status()} ${response.url()}`);
  });

  await page.waitForLoadState('networkidle');
  await expect(failedRequests).toEqual([]);
});

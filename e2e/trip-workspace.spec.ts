import { expect, test } from '@playwright/test';
test('create a trip and move through its shared workspace', async ({ page }) => {
  await page.goto('/');
  await page.getByRole('button', { name: /create your first trip/i }).click();
  await page.getByLabel('Trip name').fill('A quiet weekend');
  await page.getByLabel('Destination', { exact: true }).fill('Porto');
  await page.getByLabel('Start date').fill('2027-06-01');
  await page.getByLabel('End date').fill('2027-06-04');
  await page.getByRole('button', { name: /create trip/i }).click();
  await expect(page.locator('.trip-card').filter({ hasText: 'A quiet weekend' })).toBeVisible();
  await page.getByRole('link', { name: 'Itinerary', exact: true }).click();
  await expect(page.getByText(/A day in Porto/i)).toBeVisible();
});

import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно (зам дахь зай, кирилл үсгийг зөв кодлоно)
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;

// Аль хуудсыг шалгахаа орчны хувьсагчаар сольно:
//   DEMO=demo-v2.html npx playwright test
const DEMO = process.env.DEMO ?? 'demo-v1.html';

test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// Ажил 3: AI-ийн санал болгосон (self-healing) локатор.
// ChatGPT-ийн 3-р хувилбар (итгэлцэл: өндөр): form.auth-form button[type='submit'].
// Энэ локатор v2-ийн DOM-д (class="auth-form") тааруулсан засвар тул ЗӨВХӨН v2 дээр ажиллуулна.
// DEMO хувьсагчийг ашиглахгүй — эс бөгөөс энгийн `npx playwright test` v1 дээр унана.
test('self-healing локатор — demo-v2.html', async ({ page }) => {
  await page.goto(pageUrl('demo-v2.html'));
  const btn = page.locator("form.auth-form button[type='submit']");
  await expect(btn).toBeVisible();
  await btn.click();
});

// Ажил 3: семантик локатор — хэрэглэгчийн харж буй үүрэг (role) ба нэрээр хайна.
// id/class-аас хамаарахгүй тул v1, v2 хоёуланд ажиллах ёстой.
test(`семантик (semantic) локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  const btn = page.getByRole('button', { name: 'Нэвтрэх' });
  await expect(btn).toBeVisible();
  await btn.click();
});

# Ажил 3: Prompt ба AI-ийн түүхий гаралт (self-healing локатор)

- **AI:** ChatGPT (GPT-6, OpenAI)
- **Огноо:** 2026-12-16

## Prompt

````
Миний Playwright тест `page.locator('#loginBtn').click()` нь хуудасны шинэ хувилбар дээр
TimeoutError өгч байна — id алга болсон. Доорх шинэ DOM-д тулгуурлан эвдэрсэн #loginBtn
локаторын оронд шинэ локатор санал болго. Хэд хэдэн хувилбар өгч, тус бүрийн итгэлцлийн
түвшин (өндөр/дунд/бага) ба үндэслэлийг тайлбарла. Аль нь хамгийн найдвартай вэ?

```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```
````

## AI-ийн хариулт (засваргүй)

Шинэ DOM-д `id="loginBtn"` байхгүй болсон тул `page.locator('#loginBtn').click()` локатор ажиллахгүй. Үүнийг шинэ DOM-ийн элементүүдэд тулгуурлан дараах байдлаар солих боломжтой.

## **1. Боломжит локаторууд**

### **Хувилбар 1: Товчны текстээр сонгох**

Итгэлцэл: Өндөр

```
page.get_by_role("button", name="Нэвтрэх").click()
```

**Үндэслэл:**

- Товч нь `button` элемент.
- Хэрэглэгчид харагдах нэр нь `Нэвтрэх`.
- Playwright-ийн санал болгодог хэрэглэгчийн өнцгөөс харсан локатор.
- HTML-ийн CSS class өөрчлөгдсөн ч ажиллана.

### **Хувилбар 2: CSS class-аар сонгох**

Итгэлцэл: Дунд

```
page.locator("button.btn-primary").click()
```

**Үндэслэл:**

- Товч `btn-primary` class-тай.
- CSS class нь дизайны өөрчлөлтөөр солигдох магадлалтай.
- Ижил class-тай олон товч нэмэгдвэл ambiguity үүсэж болно.

### **Хувилбар 3: Form доторх submit товчоор сонгох**

Итгэлцэл: Өндөр

```
page.locator("form.auth-form button[type='submit']").click()
```

**Үндэслэл:**

- `auth-form` form доторх `submit` товчийг сонгоно.
- Товчны текст өөрчлөгдсөн ч ажиллана.
- Гэхдээ form-ийн class өөрчлөгдвөл локатор эвдэрнэ.

### **Хувилбар 4: Товчны текстийг CSS ашиглан сонгох**

Итгэлцэл: Дунд

```
page.locator("button:text('Нэвтрэх')").click()
```

**Үндэслэл:**

- Товчны текстээр хайна.
- Текст өөрчлөгдвөл ажиллахгүй.
- `get_by_role()`-оос семантикийн хувьд давуу талгүй.

## **2. Харьцуулалт**

| Локатор                                 | Итгэлцэл | Тогтвортой байдал |
| --------------------------------------- | -------- | ----------------- |
| `get_by_role("button", name="Нэвтрэх")` | Өндөр    | Маш сайн          |
| `button.btn-primary`                    | Дунд     | Дунд              |
| `form.auth-form button[type='submit']`  | Өндөр    | Сайн              |
| `button:text('Нэвтрэх')`                | Дунд     | Дунд              |

## **3. Хамгийн найдвартай сонголт**

Зөвлөмж

```
page.get_by_role("button", name="Нэвтрэх").click()
```

**Яагаад?**

1. Accessibility role (`button`)-д тулгуурладаг.
2. Хэрэглэгчид харагдах нэр (`Нэвтрэх`)-ийг ашигладаг.
3. CSS class болон DOM-ийн дотоод бүтцээс хамаарахгүй.
4. Playwright-ийн best practice-д нийцдэг.

Нэмэлтээр, товч харагдаж, идэвхтэй болсон эсэхийг шалгах бол:

```
login_button = page.get_by_role("button", name="Нэвтрэх")expect(login_button).to_be_visible()expect(login_button).to_be_enabled()login_button.click()
```

**Эцсийн дүгнэлт:** `page.get_by_role("button", name="Нэвтрэх")` нь одоогийн DOM-д хамгийн тохиромжтой, уншихад ойлгомжтой, засвар үйлчилгээ хийхэд хялбар локатор юм.

---

## Ажиглалт

- AI **Python** синтакс (`get_by_role`, `to_be_visible`) өгсөн. Манай тест **TypeScript** тул
  `getByRole`, `toBeVisible` болгож өөрөө хөрвүүлсэн. Prompt-д хэлийг заагаагүй нь алдаа байсан.
- Self-healing тестэд 3-р хувилбарыг (`form.auth-form button[type='submit']`) сонгосон.
  1-р хувилбар нь семантик локаторын тесттэй ижил тул харьцуулалт утгагүй болно.

# Ажил 4: Synthetic өгөгдөл: prompt-ын хувилбарууд

- **AI:** Gemini (Google), Free tier, Web, Auto mode
- **Огноо:** 2026-12-16

## Prompt v1

```
20 мөр ЗОХИОМОЛ хэрэглэгчийн өгөгдөл CSV хэлбэрээр гарга.
Багана: name,email,age,country,role
PII агуулаагүй, бодит мэт боловч бүрэн зохиомол байх.
Зөвхөн CSV (толгой мөр + 20 мөр), өөр тайлбаргүй.
```

## AI-ийн хариулт v1 → эхний `users.csv` (`results/check-v1.txt`)

Хариултын төгсгөлд Gemini «I am a model of the Gemini family…» гэсэн текст нэмсэн байсан. CSV-г эвдэхгүйн тулд хассан.

```csv
name,email,age,country,role
Batbold Erdene,batbold.erdene88@example.com,34,Mongolia,Product Manager
Saruul Tsetseg,saruul.tsetseg@example.org,27,Mongolia,UX Designer
Alex Mercer,alex.mercer91@example.net,35,Canada,Software Engineer
Elena Rostova,elena.rostova@example.com,29,Estonia,Data Analyst
Kenji Takahashi,k.takahashi42@example.org,41,Japan,DevOps Engineer
Sofia Lindqvist,sofia.lindqvist@example.net,31,Sweden,Marketing Lead
Mateo Silva,mateo.silva77@example.com,26,Brazil,Frontend Developer
Amara Okafor,amara.okafor@example.org,38,Nigeria,Operations Manager
Liam O'Connor,liam.oconnor@example.net,45,Ireland,Solutions Architect
Priya Nair,priya.nair94@example.com,32,India,QA Engineer
Lucas Meyer,lucas.meyer@example.org,28,Germany,Backend Developer
Chloe Dubois,chloe.dubois@example.net,36,France,HR Specialist
Min-jun Park,minjun.park@example.com,30,South Korea,Security Analyst
Isabella Rossi,isabella.rossi@example.org,33,Italy,Content Strategist
Noah Van Der Berg,noah.vdberg@example.net,39,Netherlands,Project Coordinator
Zara Al-Mansoor,zara.almansoor@example.com,25,United Arab Emirates,Business Analyst
Daniel Novak,daniel.novak@example.org,42,Czech Republic,Database Administrator
Hannah Smith,hannah.smith89@example.net,37,New Zealand,Customer Success Lead
Carlos Mendoza,carlos.mendoza@example.com,44,Mexico,Finance Controller
Amina Hassan,amina.hassan@example.org,29,Kenya,Mobile Developer
```

---

## Prompt v2 (ижил Gemini чатад)

```
Өмнөхтэй ижил 20 мөр ЗОХИОМОЛ хэрэглэгчийн CSV (name,email,age,country,role), гэхдээ:
- email бүр давтагдашгүй, example.com/org/net домэйнтэй
- нас 18–80 хооронд бүхэл тоо
- хоосон талбаргүй
- role нь зөвхөн: Admin, Editor, Viewer
Зөвхөн CSV гарга (толгой + 20 мөр), өөр тайлбаргүй.
```

### AI-ийн хариулт v2

Gemini **v1-ийн өгөгдлийг үгчлэн давтсан**: нэр, и-мэйл, нас ижил, `role` нь шинэ шаардлагыг (Admin/Editor/Viewer) зөрчсөн
(Product Manager, UX Designer …). Сүүлийн мөрийн төгсгөлд дахин өөрийн тухай текст нэмсэн:

```
...
Amina Hassan,amina.hassan@example.org,29,Kenya,Mobile Developer. I am a model of the Gemini family serving a prompt sent via Auto mode, operating on the Free tier for Web.

Alongside text responses, I can help with image generation and editing, video and GIF creation, music generation, file analysis, and guided learning.
```

**Дүгнэлт:** Ижил чатад өмнөх хариулт контекстэд үлдсэн тул AI шинэ шаардлагыг үл тоосон байх магадлалтай. Энэ өгөгдлийг ашиглаагүй.

---

## Prompt v3 (ШИНЭ Gemini чатад)

```
20 мөр ЗОХИОМОЛ хэрэглэгчийн CSV (name,email,age,country,role), гэхдээ:
- email бүр давтагдашгүй, example.com/org/net домэйнтэй
- нас 18–80 хооронд бүхэл тоо
- хоосон талбаргүй
- role нь зөвхөн: Admin, Editor, Viewer
Зөвхөн CSV гарга (толгой + 20 мөр), өөр тайлбаргүй.
Хариултын төгсгөлд өөрийн тухай ямар ч текст бүү нэм.
```

Өөрчлөлт: шинэ чат («Өмнөхтэй ижил» гэдгийг хассан), төгсгөлд текст нэмэхийг хориглосон.

### AI-ийн хариулт v3 (засваргүй) → эцсийн `users.csv` (`results/check-v2.txt`)

```csv
name,email,age,country,role
Batbold Erdene,batbold.erdene@example.com,34,Mongolia,Admin
Sarah Jenkins,sarah.jenkins@example.org,28,United States,Editor
Kenji Takahashi,k.takahashi@example.net,45,Japan,Viewer
Anu-Ujin Dorj,anu.dorj@example.com,22,Mongolia,Viewer
Liam O'Connor,liam.oconnor@example.org,39,Ireland,Editor
Sofia Rossi,sofia.rossi@example.net,31,Italy,Admin
Temuulen Ganbat,temuulen.g@example.com,26,Mongolia,Editor
Chloe Dubois,chloe.dubois@example.org,52,France,Viewer
Mateo Silva,mateo.silva@example.net,29,Brazil,Viewer
Hanna Lindqvist,hanna.l@example.com,41,Sweden,Admin
Narantsetseg Purev,naraa.purev@example.org,36,Mongolia,Editor
David Kim,david.kim@example.net,24,South Korea,Viewer
Elena Petrova,elena.petrova@example.com,48,Estonia,Editor
Omar Hassan,omar.hassan@example.org,33,Egypt,Viewer
Munkh-Erdene Bold,munkh.bold@example.net,19,Mongolia,Viewer
Priya Patel,priya.patel@example.com,37,India,Admin
Lucas Weber,lucas.weber@example.org,61,Germany,Viewer
Amina Diallo,amina.diallo@example.net,27,Senegal,Editor
Tuvshinbayar Suren,tuvshin.s@example.com,55,Mongolia,Admin
Grace Taylor,grace.taylor@example.org,74,Canada,Viewer
```

Бүх шаардлагыг хангасан: 20 давтагдашгүй и-мэйл, нас 19–74, хоосон талбаргүй, role зөвхөн Admin/Editor/Viewer, нэмэлт текстгүй.

## users-bad.csv: санаатай суулгасан асуудлууд

`users.csv`-ээс хуулж, асуудлын төрөл бүрээс дор хаяж нэгийг санаатай суулгасан. Файлыг Claude-аар бэлтгүүлж, мөр бүрийг өөрөө шалгасан (мөрийн дугаар: толгой = 1).

| Мөр | Талбар | Суулгасан утга | Асуудлын төрөл |
|---|---|---|---|
| 4 | email | `alex.mercer91example.net` | и-мэйл формат ('@' байхгүй) |
| 7 | age | `200` | нас мужаас гадуур |
| 10 | name | (хоосон) | хоосон талбар |
| 13 | email | `batbold.erdene88@example.com` | и-мэйл давхардсан (мөр 2-той) |
| 16 | age | `abc` | нас тоо биш |
| 18 | email | `daniel.novak@exampleorg` | и-мэйл формат (домэйнд '.' байхгүй) |
| 21 | age | `-5` | нас мужаас гадуур |

Нийт **7 асуудал**. `check_data.py` бүгдийг нь олох ёстой (`results/check-bad.txt`).

---

## check_data.py: Claude бичсэн

- **AI:** Claude (Anthropic)
- **Огноо:** 2026-12-16
- **Prompt (товч):** Лабын шаардлагын дагуу (мөрийн тоо, хоосон талбар, и-мэйлийн формат/давхардал, 0<age<120, толгой = мөр 1)
  `check_data.py`-ийг бүтнээр нь бичиж өгөхийг хүссэн.
- **Хариулт:** `check_data.py` (репод байгаа хувилбар). `users-bad.csv` дээр суулгасан 7 асуудлыг бүгдийг олсон.

---

## check_data.py: өөрөө дахин бичсэн

- **Огноо:** 2026-12-16
- Claude-ийн бичсэн эхний хувилбарын оронд Claude-ийн өгсөн хоосон skeleton (`read_rows`, `find_empty`, `find_bad_emails`,
  `find_bad_ages`, `find_duplicate_emails` гэсэн функцийн нэр, docstring) дээр функц бүрийн их биеийг өөрөө бичсэн.
- Claude кодыг ажиллуулж хянасан: `users-bad.csv` дээр 7 асуудлыг бүгдийг, `users.csv` дээр 0 асуудал олсон.


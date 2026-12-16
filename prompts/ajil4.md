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

## AI-ийн хариулт v1 (засваргүй) → `users.csv`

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

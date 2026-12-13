# Support Assistant

یک دستیار پشتیبانی ساده با Python که برای تمرین مفاهیم اولیه‌ی Agentic AI ساختم.

این برنامه می‌تونه سؤال‌های کاربر رو در مجموعه‌ای از سؤالات متداول (FAQ) جست‌وجو کنه و در صورت پیدا نکردن پاسخ، یک تیکت پشتیبانی ثبت کنه.

## قابلیت‌ها

- جست‌وجو در سؤالات متداول
- نمایش اطلاعات تیکت با استفاده از شناسه
- ثبت تیکت جدید
- ذخیره اطلاعات در فایل‌های JSON
- حفظ اطلاعات تیکت‌ها بعد از بسته شدن برنامه
- مدیریت ورودی‌های نامعتبر

## تکنولوژی‌ها

- Python
- JSON
- pathlib
- Git

## نحوه اجرا


سپس اجرا کنید:
```bash
python main.py
```
## دستورات برنامه

|Command | Description|
|---|---|
|"help (search text)"| Search the FAQ|
|"report"| Create a new support ticket|
|"status (ticket id)"| Check ticket information|
|"commands"| Show available commands|
|"exit"| Exit the application|

## ساختار فایل‌ها

- "main.py": منطق اصلی برنامه و مدیریت دستورات
- "faq.json": اطلاعات سؤالات متداول
- "tickets.json": اطلاعات تیکت‌های ثبت‌شده
- "TESTS.md": تست‌های دستی پروژه

## نمونه اجرا

جست‌وجوی یک سؤال:
```bash
Enter a command: help git
Q: What is a Git branch?
A: A branch is an independent line of development.
```
ثبت تیکت:

```bash
Enter a command: report
Title: Cannot connect to server
Description: The server connection fails.
Ticket created successfully. ID: 4
```

## محدودیت‌ها

در این نسخه، جست‌وجو بر اساس قوانین ساده و تطبیق متن انجام می‌شه و از مدل زبانی یا API هوش مصنوعی استفاده نشده.

این پروژه بیشتر برای تمرین ساختار یک دستیار پشتیبانی، مدیریت دستورات و کار با داده‌ها طراحی شده.
# تست‌های پروژه Support Assistant


##  Manual Tests :

تست‌ها به‌صورت دستی و از طریق ترمینال انجام شده‌اند.

|#| Test Scenario| Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
|01| Application startup| "python main.py"| Welcome message and command list| Welcome message and command list displayed| Passed |
|02| FAQ search| "help git"| Display related FAQ results| Related results displayed| Passed |
|03| Case-insensitive search| "help PYTHON"| Display matching FAQ results| Matching results displayed | Passed|
|04| No matching FAQ| "help xyz123"| Display no-result message| No-result message displayed| Passed |
|05| Empty help query| "help"| Display usage message| Usage message displayed| Passed |
|06| Create a ticket| "report"| Create and save a new ticket| Ticket created successfully| Passed |
|07| Empty ticket fields| Blank title or description| Ask for the field again| Field requested again| Passed |
|08| Existing ticket lookup| "status 1"| Display ticket information| Ticket information displayed| Passed |
|09| Invalid ticket ID| "status abc"| Display validation error| Validation error displayed| Passed |
|10| Missing ticket| "status 999"| Display ticket not found| Ticket not found message displayed| Passed |
|11| Ticket persistence| Restart application and run "status 4"| Display previously saved ticket| Saved ticket displayed| Passed |
|12| Unknown and empty commands| "hello" / Empty input| Display command guide| Command guide displayed| Passed |
|13| Commands list| "commands"| Display available commands| Command list displayed| Passed |
|14| Exit command| "exit"| Close the application| Application closed| Passed |

## File Error Tests

برای بررسی مدیریت خطاهای فایل‌ها، این موارد هم بررسی شدند.

|#| Test Scenario| Expected Result| Status|
|---|---|---|---|
|15| Missing FAQ file| Display a clear error message| Passed
|16| Missing tickets file| Start with an empty ticket list| Passed
|17| Invalid FAQ JSON| Display a clear error message| Passed
|18| Invalid tickets JSON| Display a clear error message| Passed

## نتیجه

تست‌های انجام‌شده نشون دادن که قابلیت‌های اصلی برنامه درست کار می‌کنن.

همچنین ذخیره‌سازی اطلاعات تیکت‌ها و بازیابی اون‌ها بعد از اجرای مجدد برنامه بررسی شده است.
# زمان مطالعه

## what is this?
یک کد داریم که میزان زمان مطالعه یک دانش اموز رو حساب میکنه تو جوری این تابع رو کامل کن که بیشترین درسی که خونده و کمترین درس رو پیدا کنه 
نکته: در این تسک نباید از تابع های اماده min & max .استفاده کنیم

### خروجی : 
```bash
Max minutes: English 64
Min minutes: History 10
```
### تابع پیش فرض:
```bash
STUDY_TIMES = [("Math", 45),("Physics", 30),("English", 64),("Biology", 22),("History", 10),("Chemistry", 50),]

def study_time():
    #pass
    #pass
    return 


max_task, min_task = study_time(STUDY_TIMES)

print(f"Max minutes: {max_task[0]} {max_task[1]}")
print(f"Min minutes: {min_task[0]} {min_task[1]}")
```

## code(answer)
```bash
STUDY_TIMES = [("Math", 45),("Physics", 30),("English", 64),("Biology", 22),("History", 10),("Chemistry", 50),]

def study_time(tasks):

    min_task = tasks[0]
    max_task = tasks[0]
    i = 0

    while i < len(tasks):
        if tasks[i][1] < min_task[1]:
            min_task = tasks[i]

        if tasks[i][1] > max_task[1]:
            max_task = tasks[i]

        i += 1

    return max_task, min_task


max_task, min_task = study_time(STUDY_TIMES)

print(f"Max minutes: {max_task[0]} {max_task[1]}")
print(f"Min minutes: {min_task[0]} {min_task[1]}")
```
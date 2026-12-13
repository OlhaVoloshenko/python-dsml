# import datetime 
# модуль datetime

# now = datetime.datetime.now()
# print(now)

# об'єкт datetime просто витягуємо з модуля:

# from datetime import datetime

# current_datetime = datetime.now()

# print(current_datetime.year)
# print(current_datetime.month)
# print(current_datetime.day)
# print(current_datetime.minute)
# print(current_datetime.second)
# print(current_datetime.microsecond)
# print(current_datetime.tzinfo)

# //////////////////////

# отримаємо час без дати та дату без часу

# from datetime import datetime

# current_datetime = datetime.now()
# print(current_datetime.date())
# print(current_datetime.time())
# /////////////////////// комбінація об'єктів дати та часу

# import datetime

# date_part = datetime.date(2026, 12, 8)
# time_part = datetime.time(18, 18, 48)

# combined_datetime = datetime.datetime.combine(date_part, time_part)

# print(combined_datetime)

# ////////////////////////створення об'єкта datetime з певною датою://////////////////

# import datetime

# specific_datetime = datetime.datetime(year=2026, month=12, day=8)

# print(specific_datetime)

# /////////////////////////////////////створення об'єкта datetime з певною датою та часом:////////////

# import datetime

# # specific_datetime = datetime.datetime(year=2027, month=1, day=1, hour=23, minute=59, second=59)


# specific_datetime = datetime.datetime(2020, 1, 7, 14, 30, 15)

# print(specific_datetime)

# ////////////////////////день тижня///////////////////

# from datetime import datetime

# now = datetime.now()

# day_of_week = now.weekday()

# print(f"Сьогодні {day_of_week}")


# ///////////////////////

# from datetime import datetime

# # Створення двох об'єктів datetime
# datetime1 = datetime(2023, 3, 14, 12, 0)
# datetime2 = datetime(2023, 3, 15, 12, 0)

# # Порівняння дат
# print(datetime1 == datetime2)  # False, тому що дати не однакові
# print(datetime1 != datetime2)  # True, тому що дати різні
# print(datetime1 < datetime2)   # True, тому що datetime1 передує datetime2
# print(datetime1 > datetime2)   # False, тому що datetime1 не наступає за datetime2
# /////////////////////////////////
# from datetime import timedelta

# delta = timedelta(
#     days = 50,
#     seconds = 27,
#     microseconds = 10,
#     milliseconds = 29000,
#     minutes = 5,
#     hours = 8,
#     weeks = 2
# )
# print(delta)
# ////////////////////////////
# from datetime import datetime

# seventh_day_2019 = datetime(year=2019, month=1, day=7, hour=14)
# seventh_day_2020 = datetime(year=2020, month=1, day=7, hour=14)

# difference = seventh_day_2020 - seventh_day_2019
# print(difference)  # 365 days, 0:00:00
# print(difference.total_seconds())  # 31536000.0
# /////////////////////////////////////////

# from datetime import datetime, timedelta

# now = datetime.now()
# future_datetime = now + timedelta(days = 10)

# print(future_datetime)

# //////////////////////////////////

# from datetime import datetime, timedelta

# seventh_day_2020 = datetime(year=2020, month=1, day=7, hour=14)
# four_weeks_interval = timedelta(weeks=4)

# print(seventh_day_2020 + four_weeks_interval)  # 2020-02-04 14:00:00
# print(seventh_day_2020 - four_weeks_interval)  # 2019-12-10 14:00:00

# ////////////////////////////////////

# from datetime import datetime

# date = datetime(year = 2023, month = 12, day = 18)

# # Отримання порядкового номера

# ordinal_number = date.toordinal()

# print(f"Порядковий номер дати {date} становить {ordinal_number}")
# ////////////////////////////
# from datetime import datetime

# # Встановлення дати спалення Москви Наполеоном (14 вересня 1812 року)
# napoleon_burns_moscow = datetime(year=1812, month=9, day=14)

# # Поточна дата
# current_date = datetime.now()

# # Розрахунок кількості днів
# days_since = current_date.toordinal() - napoleon_burns_moscow.toordinal()
# print(days_since)
# /////////////////////////

# from datetime import datetime

# # Поточний час
# now = datetime.now()

# # Конвертація datetime в timestamp
# timestamp = datetime.timestamp(now)
# print(timestamp)  # Виведе timestamp поточного часу

# from datetime import datetime

# # Припустимо, є timestamp
# timestamp = 1796829320.564034

# # Конвертація timestamp назад у datetime
# dt_object = datetime.fromtimestamp(timestamp)
# print(dt_object)  # Виведе відповідний datetime


# ////////////////////////////////////////////////////
# from datetime import datetime

# now = datetime.now()

# # Форматування дати і часу
# formatted_date = now.strftime("%Y-%m-%d %H:%M:%S")
# print(formatted_date) 

# # Форматування лише дати
# formatted_date_only = now.strftime("%A, %d %B %Y")
# print(formatted_date_only)

# # Форматування лише часу
# formatted_time_only = now.strftime("%I:%M %p")
# print(formatted_time_only)  

# # Форматування лише дати
# formatted_date_only = now.strftime("%d.%m.%Y")
# print(formatted_date_only)

# //////////////////////////////////////////////
# from datetime import datetime

# date_string = "2026.12.09"

# # Перетворення рядка у об'єкт datetime

# datetime_object = datetime.strptime(date_string, "%Y.%m.%d")

# print(datetime_object) # Виведе об'єкт datetime, що відповідає вказаній даті та часу
# //////////////////////////////////////////////////////////////////////
# from datetime import datetime

# date_string = "2024.01.01"

# def string_to_date(date_string):
    
#     converted_date = string_to_date(date_string)
#     print(converted_date)
# def date_to_string(date):
#     date_string = date_string.strftime(date, "%A, %d %B %Y")
#     print(date_string)


    # def string_to_date(date_string):
#     date_string = "2026.12.09"
#     datetime_string_converted = string_to_date(date_string)   
#     print(datetime_string_converted)
# def date_to_string(date):
#     date_string = date_to_string(datetime_string_converted)
#     print(date_string)

    #     date_string = "2024.01.01"
    #     converted_date = string_to_date(date_string)
    #     print(converted_date)
    # def date_to_string(date):
    #     date_string = date_string.strftime(converted_date, "%A, %d %B %Y")
    #     print(date_string)
# //////////////////////////////ISO FORMAT/////////////////////////////////////

# from datetime import datetime
# iso_date_string = "2026-12-14T15:41:29.992996"

# # Конвертація з ISO формату

# date_from_iso = datetime.fromisoformat(iso_date_string)
# print(date_from_iso)

# # //////////////////////////////

# from datetime import datetime

# now = datetime.now()

# day_off_week = now.isoweekday()

# print(f"СЬогодні {day_off_week}") #Повертає 5 день у п'ятницю

# ///////////////////////////////////////////////

# from datetime import datetime

# now = datetime.now()

# date_iso_calendar = now.isocalendar()

# print(f"ISO рік: {date_iso_calendar[0]}, ISO тиждень: {date_iso_calendar[1]}, ISO день тижня: {date_iso_calendar[2]}")


# //////////////////////////////Робота з часовими зонами///////////////////////////

# from datetime import datetime, timezone

# local_now = datetime.now()
# utc_now = datetime.now(timezone.utc)

# print(local_now)
# print(utc_now)

# ////////////////////////////////////

# from datetime import datetime, timezone, timedelta

# utc_time = datetime.now(timezone.utc)

# # Створення часової зони для Східного часового поясу (UTC-5)

# eastern_time = utc_time.astimezone(timezone(timedelta(hours=-5)))

# print(eastern_time)

# /////////////////////////////////

# from datetime import datetime, timezone, timedelta

# # Припустимо, місцевий час належить до часової зони UTC+2
# local_timezone = timezone(timedelta(hours=2))
# local_time = datetime(year=2023, month=3, day=14, hour=12, minute=30, second=0, tzinfo=local_timezone)

# # Конвертація локального часу в UTC
# utc_time = local_time.astimezone(timezone.utc)
# print(utc_time)  # Виведе час в UTC

# ////////////////////////////////////////////////

# from datetime import datetime, timezone, timedelta

# # Час у конкретній часовій зоні
# timezone_offset = timezone(timedelta(hours=2))  # Наприклад, UTC+2
# timezone_datetime = datetime(year=2023, month=3, day=14, hour=12, minute=30, second=0, tzinfo=timezone_offset)

# # Конвертація у формат ISO 8601
# iso_format_with_timezone = timezone_datetime.isoformat()
# print(iso_format_with_timezone)

# ///////////////////////////////////////Робота з часом//////////////////////////////

# import time

# current_time = time.time()
# print(f"Поточний час: {current_time}")

# /////////////////////////////////time.sleep(seconds)///////////////////

# import time

# print("Початок паузи")

# time.sleep(15)
# print("Кінець паузи")

# ///////////////////time.ctime([seconds])///////////////////////

# import time
# current_time = time.time()
# print(f"Поточний час: {current_time}")

# readable_time = time.ctime(current_time)
# print(f"Читабельний час: {readable_time}")

# //////////////Метод time.localtime([seconds]) перетворює часову мітку в структуру struct_time у місцевій часовій зоні.///////////

# import time
# current_time = time.time()
# print(f"Поточний час: {current_time}")

# local_time = time.localtime(current_time)
# print(f"Місцевий час: {local_time}")

# //////////////
# import time
# current_time = time.time()
# print(f"Поточний час: {current_time}")

# struct_local_time = time.gmtime(current_time)
# print(f"Локальний структурований час: {struct_local_time}")

# //////////////////////time.perf_counter()////////////////////////

# import time

# # Записуємо час на початку виконання
# start_time = time.perf_counter()
# # Виконуємо якусь операцію
# for _ in range(1_000_000):
#     pass # Просто проходить цикл мільйон разів

# # Записуємо час після виконання операції
# end_time = time.perf_counter()

# # Розраховуємо та виводимо час виконання

# execution_time = end_time - start_time

# print(f"Час виконання: {execution_time} секунд")

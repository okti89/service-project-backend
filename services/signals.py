import calendar


# ServicePayment muhasebe senkronu model tarafinda odeme-satiri bazli yapiliyor;
# ServiceOperations uzerinden ayrica muhasebe geliri olusturulmaz.


def add_months(sourcedate, months):
    month = sourcedate.month - 1 + months
    year = sourcedate.year + month // 12
    month = month % 12 + 1
    day = min(sourcedate.day, calendar.monthrange(year, month)[1])
    return sourcedate.replace(year=year, month=month, day=day)

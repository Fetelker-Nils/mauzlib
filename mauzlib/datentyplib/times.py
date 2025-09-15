# time_date_datetime.py

class Time:
    def __init__(self, hours=0, minutes=0, seconds=0):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
        self._normalize()

    def _normalize(self):
        extra_min, self.seconds = divmod(self.seconds, 60)
        self.minutes += extra_min
        extra_hr, self.minutes = divmod(self.minutes, 60)
        self.hours += extra_hr
        self.hours %= 24  # 24-Stunden-Format

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def __add__(self, other):
        if isinstance(other, Time):
            return Time(self.hours + other.hours, self.minutes + other.minutes, self.seconds + other.seconds)
        return NotImplemented

    def __sub__(self, other):
        if isinstance(other, Time):
            total_sec = self.to_seconds() - other.to_seconds()
            return Time.from_seconds(total_sec)
        return NotImplemented

    def __iadd__(self, other):
        if isinstance(other, Time):
            self.hours += other.hours
            self.minutes += other.minutes
            self.seconds += other.seconds
            self._normalize()
            return self
        return NotImplemented

    def __isub__(self, other):
        if isinstance(other, Time):
            total_sec = self.to_seconds() - other.to_seconds()
            t = Time.from_seconds(total_sec)
            self.hours, self.minutes, self.seconds = t.hours, t.minutes, t.seconds
            return self
        return NotImplemented

    def __eq__(self, other):
        return isinstance(other, Time) and self.to_seconds() == other.to_seconds()

    def __lt__(self, other):
        return isinstance(other, Time) and self.to_seconds() < other.to_seconds()

    def __le__(self, other):
        return self < other or self == other

    def __gt__(self, other):
        return not self <= other

    def __ge__(self, other):
        return not self < other

    def to_seconds(self):
        return self.hours * 3600 + self.minutes * 60 + self.seconds

    @classmethod
    def from_seconds(cls, total_seconds):
        total_seconds %= 24*3600
        h, rem = divmod(total_seconds, 3600)
        m, s = divmod(rem, 60)
        return cls(h, m, s)


class Date:
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day
        self._normalize()

    def _normalize(self):
        while True:
            dim = self.days_in_month[self.month - 1]
            if self.month == 2 and self.is_leap_year():
                dim += 1
            if self.day > dim:
                self.day -= dim
                self.month += 1
                if self.month > 12:
                    self.month = 1
                    self.year += 1
            elif self.day < 1:
                self.month -= 1
                if self.month < 1:
                    self.month = 12
                    self.year -= 1
                dim = self.days_in_month[self.month - 1]
                if self.month == 2 and self.is_leap_year():
                    dim += 1
                self.day += dim
            else:
                break

    def is_leap_year(self):
        return (self.year % 4 == 0 and self.year % 100 != 0) or (self.year % 400 == 0)

    def __str__(self):
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"

    def __add__(self, days):
        if isinstance(days, int):
            return Date(self.year, self.month, self.day + days)
        return NotImplemented

    def __sub__(self, other):
        if isinstance(other, Date):
            return self.to_ordinal() - other.to_ordinal()
        elif isinstance(other, int):
            return Date(self.year, self.month, self.day - other)
        return NotImplemented

    def __iadd__(self, days):
        if isinstance(days, int):
            self.day += days
            self._normalize()
            return self
        return NotImplemented

    def __isub__(self, days):
        if isinstance(days, int):
            self.day -= days
            self._normalize()
            return self
        return NotImplemented

    def __eq__(self, other):
        return isinstance(other, Date) and (self.year, self.month, self.day) == (other.year, other.month, other.day)

    def __lt__(self, other):
        return isinstance(other, Date) and (self.year, self.month, self.day) < (other.year, other.month, other.day)

    def __le__(self, other):
        return self < other or self == other

    def __gt__(self, other):
        return not self <= other

    def __ge__(self, other):
        return not self < other

    def to_ordinal(self):
        """Ein einfacher Zähler für Vergleichs-/Subtraktionszwecke"""
        y, m, d = self.year, self.month, self.day
        n = d
        for month in range(1, m):
            n += self.days_in_month[month - 1]
            if month == 2 and self.is_leap_year():
                n += 1
        n += 365 * (y - 1)
        n += (y - 1)//4 - (y - 1)//100 + (y - 1)//400
        return n


class DateTime:
    def __init__(self, year, month, day, hours=0, minutes=0, seconds=0):
        self.date = Date(year, month, day)
        self.time = Time(hours, minutes, seconds)

    def __str__(self):
        return f"{self.date} {self.time}"

    def __add__(self, other):
        if isinstance(other, Time):
            new_time = self.time + other
            new_date = self.date
            if new_time.hours < self.time.hours:
                new_date += 1
            return DateTime(new_date.year, new_date.month, new_date.day, new_time.hours, new_time.minutes, new_time.seconds)
        elif isinstance(other, int):
            return DateTime(self.date.year, self.date.month, self.date.day + other, self.time.hours, self.time.minutes, self.time.seconds)
        return NotImplemented

    def __sub__(self, other):
        if isinstance(other, DateTime):
            days = self.date - other.date
            seconds = self.time.to_seconds() - other.time.to_seconds()
            return days * 86400 + seconds
        elif isinstance(other, Time):
            new_time = self.time - other
            new_date = self.date
            if new_time.hours > self.time.hours:  # Zeit unter null
                new_date -= 1
            return DateTime(new_date.year, new_date.month, new_date.day, new_time.hours, new_time.minutes, new_time.seconds)
        elif isinstance(other, int):
            return DateTime(self.date.year, self.date.month, self.date.day - other, self.time.hours, self.time.minutes, self.time.seconds)
        return NotImplemented

    def __iadd__(self, other):
        if isinstance(other, Time):
            self.time += other
            if self.time.hours < other.hours:
                self.date += 1
            return self
        elif isinstance(other, int):
            self.date += other
            return self
        return NotImplemented

    def __isub__(self, other):
        if isinstance(other, Time):
            self.time -= other
            if self.time.hours > other.hours:
                self.date -= 1
            return self
        elif isinstance(other, int):
            self.date -= other
            return self
        return NotImplemented

    def __eq__(self, other):
        return isinstance(other, DateTime) and self.date == other.date and self.time == other.time

    def __lt__(self, other):
        return isinstance(other, DateTime) and (self.date < other.date or (self.date == other.date and self.time < other.time))

    def __le__(self, other):
        return self < other or self == other

    def __gt__(self, other):
        return not self <= other

    def __ge__(self, other):
        return not self < other
    
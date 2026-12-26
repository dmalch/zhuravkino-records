# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("prohor_petrovich_baklanov",
       mention("r1:Журавкино/57-6-168/1836/birth/m41/godfather", "prohor_petrovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f1/father", "prohor_petrovich_baklanov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f25/godfather", "prohor_petrovich_baklanov"),
       mention("r1:Журавкино/57-1-405/1839/birth/m20/father", "prohor_petrovich_baklanov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m38/godfather", "prohor_petrovich_baklanov"))

# ai: Жена Прохора Петровича Бакланова из Авдалова, крестьянина помещицы Елизаветы Дмитриевны
# ai: Слепцовой. Отчество пишут «Андреева» (1838, женская № 1) и «Андрианова» (1839, мужская № 20).
person("agafja_andreevna_baklanova",
       mention("r1:Журавкино/57-6-181/1838/birth/f1/mother", "agafja_andreevna_baklanova"),
       mention("r1:Журавкино/57-1-405/1839/birth/m20/mother", "agafja_adrianovna_baklanova"),
       name=Name(aliases=["Адриановна"]))

person("anna_jakovlevna_baklanova",
       mention("r1:Журавкино/57-1-405/1839/birth/m31/godmother", "anna_jakovlevna_baklanova"),
       mention("r1:Журавкино/57-1-406/1840/birth/f5/godmother", "anna_jakovlevna_baklanova"),
       mention("r1:Журавкино/57-1-406/1840/birth/f11/godmother", "anna_jakovlevna_baklanova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m34/godmother", "anna_jakovlevna_baklanova"))

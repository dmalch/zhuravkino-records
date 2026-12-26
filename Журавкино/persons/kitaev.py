# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Residence, mention, person

person("vasilij_iosifovich_kitaev",
       mention("r1:Журавкино/57-6-68/1809/birth/m6/child", "vasilij_iosifovich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/2/member6", "vasilij_iosifovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member4", "vasilij_iosifovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m21/father", "vasilij_iosifovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m6/relative1", "vasilij_iosifovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member5", "vasilij_iosifovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m41/father", "vasilij_iosifovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m28/relative1", "vasilij_iosifovich_kitaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f25/father", "vasilij_iosifovich_kitaev"))

person("petr_vasilevich_kitaev",
       mention("r1:Журавкино/57-6-168/1836/birth/m41/child", "petr_vasilevich"),
       mention("r1:Журавкино/57-6-181/1838/death/m28/deceased", "petr_vasilevich_kitaev"))

person("feodosija_samuilovna",
       mention("r1:Журавкино/57-6-148/1832/birth/m5/godmother", "feodosija_samuilovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m21/mother", "feodosija_samuilovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member12", "feodosija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m41/mother", "feodosija_samuilovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f13/godmother", "feodosija_samuilovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f25/mother", "feodosija_samuilovna_kitaeva"),
       fixed=[Residence("Авдалово")])

# ai: Жена Петра Иосифовича, крестьянина Анастасии Ивановны Слепцовой; в ревизии 1834 года записана
# ai: с ним (двор 1).
person("tatjana_ionovna",
       mention("r1:Журавкино/12-1-688/1816/household/4а/member5", "tatjana_ionovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f36/godmother", "tatjana_ionovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m51/mother", "tatjana_ionovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member10", "tatjana"),
       mention("r1:Журавкино/57-6-168/1836/birth/f2/mother", "tatjana_ionovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m21/godmother", "tatjana_ionovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f11/mother", "tatjana_ionovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f44/godmother", "tatjana_ionovna"),
       mention("r1:Журавкино/57-1-406/1840/birth/f18/mother", "tatjana_ionovna_kitaeva"))

person("semen_fedorovich_kitaev",
       mention("r1:Журавкино/57-1-409/1842/marriage/5/witness2", "semen_fedorovich_kitaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/15/witness1", "semen_fedorovich_kitaev"))

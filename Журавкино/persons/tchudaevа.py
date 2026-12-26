# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("praskovja_mihajlovna_chudaeva",
       mention("r1:Журавкино/57-1-405/1839/birth/f39/child", "praskovja_mihajlovna_chudaeva"),
       mention("r1:Журавкино/57-6-225/1841/death/f10/deceased", "praskovja_mihajlovna"))

person("agafja_fedorovna_chudaeva",
       mention("r1:Журавкино/57-1-395/1817/marriage/7/bride", "agafja_fedorovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m26/mother", "agafja_fedorovna_chudaeva"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member4", "agafja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m3/mother", "agafja_fedorovna_chudaeva"),
       name=Name(aliases=["Чудайкина"]))

person("natalja_lavrentievna_chudaikina",
       mention("r1:Журавкино/57-1-397/1823/marriage/3/bride", "natalja_lavrentievna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m9/mother", "natalja_lavrentievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member15", "natalja"),
       mention("r1:Журавкино/57-6-168/1836/birth/m13/mother", "natalja_lavrentievna_chudaeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/f2/mother", "natalja_lavrentievna_chudaeva"),
       name=Name(surname="Чудаева", aliases=["Чудайкина"]))

person("efimija_mihajlovna_chudaeva",
       mention("r1:Журавкино/57-6-124/1827/marriage/10/bride", "efimija_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/72/member5", "efimija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m29/mother", "efimija_mihajlovna_chudaeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/m12/mother", "efimija_mihajlovna_chudaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/m8/mother", "efimija_mihajlovna_chudaeva"),
       mention("r1:Журавкино/57-1-423/1849/birth/m15/godmother", "efimija_mihajlovna_chudaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/82/member4", "efimija_mihajlovna"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f10/godmother", "efimija_mihajlovna_chudaeva"),
       mention("r1:Журавкино/57-6-378/1854/birth/m13/godmother", "efimija_mihajlovna_chudaeva"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m34/godmother", "efimija_mihajlovna_chudaeva"),
       name=Name(aliases=["Чудайкина"]))

person("evdokija_jakovlevna_chudaeva",
       mention("r1:Журавкино/57-6-168/1836/birth/f11/mother", "evdokija_jakovlevna_chudaeva"),
       mention("r1:Журавкино/57-6-181/1838/birth/m1/mother", "evdokija_jakovlevna_chudaeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/f39/mother", "evdokija_jakovlevna_chudaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/m2/mother", "evdokija_jakovlevna_chudaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/59/member9", "evdokija_jakovlevna"),
       name=Name(aliases=["Чудайкина"]))

person("pelageja_mihajlovna_chudaeva",
       mention("r1:Журавкино/57-6-168/1836/birth/f11/child", "pelageja_mihajlovna_chudaeva"),
       mention("r1:Журавкино/57-6-172/1837/death/f7/deceased", "pelageja_mihajlovna_chudaeva"))

person("tatjana_nikiforovna_chudaeva",
       mention("r1:Журавкино/57-6-105/1822/birth/f11/godmother", "tatjana_nikiforovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/12/member9", "tatjana"),
       mention("r1:Журавкино/57-6-172/1837/birth/m4/mother", "tatjana_nikiforovna_chudaeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/m17/mother", "tatjana_nikiforovna_chudaeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/f21/mother", "tatjana_nikiforovna_chudaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/12/member6", "tatjana_nikiforovna"))

person("mavra_fokichna_chudaeva",
       mention("r1:Журавкино/57-6-100/1820/birth/f13/godmother", "mavra_fokichna"),
       mention("r1:Журавкино/57-6-100/1820/marriage/13/bride", "mavra_fokichna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f7/godmother", "mavra_fokichna"),
       mention("r1:Журавкино/57-6-114/1824/marriage/1/witness4", "mavra_fokichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/79/member5", "mavra"),
       mention("r1:Журавкино/57-6-172/1837/birth/m9/mother", "mavra_fokichna_chudaeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/m28/mother", "mavra_fokichna_chudaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/89/member7", "marfa_fokichna"),
       name=Name(given="Марфа", aliases=["Мавра"]))

person("vasilisa_ivanovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f20/child", "vassa_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member5", "vassa_ivanovna"),
       mention("r1:Журавкино/57-1-406/1840/marriage/5/bride", "vassa_ivanovna_boldankova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m17/mother", "vassa_ivanovna_chudaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member7", "vasilisa_ivanovna_chudajkina"),
       name=Name(given="Василиса", surname="Чудаева", aliases=["Васса", "Чудайкина"]))

# ai: Из Каргашина, венчана в 1849 году (№ 8).
person("irina_kirillovna_chudaeva",
       mention("r1:Журавкино/57-1-423/1849/marriage/8/bride", "irina_kirillovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/59/member12", "irina_kirillovna"),
       mention("r1:Журавкино/57-6-367/1853/birth/f7/mother", "irina_kirillovna_chudaeva"),
       mention("r1:Журавкино/57-6-378/1854/birth/m12/mother", "irina_kirillovna_chudaeva"),
       mention("r1:Журавкино/57-6-450/1861/birth/f10/mother", "irina_kirillovna"),
       name=Name(aliases=["Чудайкина"]))

person("feodosija_matveevna_chudaeva",
       mention("r1:Журавкино/57-1-405/1839/birth/m12/godmother", "feodosija_matveevna_chudaeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/f39/godmother", "feodosija_matveevna_chudaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/m2/godmother", "feodosija_matveevna_chudaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/m8/godmother", "feodosija_matveevna_chudaeva"))

person("olga_efimovna_2",
       mention("r1:Журавкино/57-6-225/1841/birth/f21/child", "olga_efimovna_chudaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/12/member7", "olga_efimovna"))

person("marina_prohorovna_chudaeva",
       mention("r1:Журавкино/57-6-225/1841/birth/f21/godmother", "marina_prohorovna_chudaeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/m39/godmother", "marina_prohorovna_chudaeva"))

# ai: Дочь Алексея Егоровича и Натальи Лаврентьевны: родилась 14.01.1839 (женская № 2), умерла
# ai: 9.08.1839 (женская № 7), «полгода».
person("ksenija_alekseevna_chudaeva",
       mention("r1:Журавкино/57-1-405/1839/birth/f2/child", "ksenija_alekseevna_chudaeva"),
       mention("r1:Журавкино/57-1-405/1839/death/f7/deceased", "ksenija_alekseevna"))

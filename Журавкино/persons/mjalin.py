# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("terentij_mefodievich_mjalin",
       mention("r1:Журавкино/12-1-1385/1834/household/61/member5", "terentij_nefedovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f16/father", "terentij_mefodievich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m4/godfather", "terentij_mefodievich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f15а/father", "terentij_mefodievich_mjalin"),
       mention("r1:Журавкино/57-1-406/1840/birth/m2/father", "terentij_mefodievich_meleshkin"),
       mention("r1:Журавкино/57-1-406/1840/death/m14/relative1", "terentij_mefodievich_mjalin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f18/father", "terentij_mefodievich_malin"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member9", "terentij_nefedovich"),
       name=Name(surname="Мялин", aliases=["Неофитович", "Нефедович", "Мелешкин", "Малин"]))

person("varvara_onisimovna_mjalina",
       mention("r1:Журавкино/57-6-124/1827/birth/f33/godmother", "varvara_onisimovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f33/godmother", "varvara_onisimovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m45/godmother", "varvara_onisimovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m48/godmother", "varvara_onisimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member4", "varvara_mihajlovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f16/mother", "varvara_onisimovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f15а/mother", "varvara_onisimovna_mjalina"),
       mention("r1:Журавкино/57-1-406/1840/birth/m2/mother", "varvara_onisimovna_meleshkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f18/mother", "varvara_onisimovna_malina"),
       name=Name(surname="Мялина", aliases=["Михайловна", "Мелешкина", "Малина"]))

person("varvara_terentievna_mjalina",
       mention("r1:Журавкино/57-6-172/1837/birth/f15а/child", "varvara_terentevna_mjalina"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member14", "varvara_terentevna"))

# ai: В 1842 году (женская № 29) назван «Амельяновым», по деду; отец по ревизии 1850 года (двор 69)
# ai: Гавриил Емельянович. Жена Фёкла Ефремовна и дочь Пелагея в обеих записях те же.
person("perfil_gavriilovich_mjalin",
       mention("r1:Журавкино/57-6-65/1808/birth/m6/child", "porfirij_gavriilovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m25/father", "perfil_gavriilovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f19/father", "perfil_gavriilovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f10/relative1", "perfil_gavriilovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m16/father", "perfil_gavriilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/61/member8", "perfil_gavriilovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f14/father", "perfil_gavriilovich_mjalin"),
       mention("r1:Журавкино/57-1-406/1840/birth/m6/father", "perfil_gavriilovich_djudjaev"),
       mention("r1:Журавкино/57-1-406/1840/death/m9/relative1", "perfil_gavriilovich_djudjaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f29/father", "perfil_emeljanovich_melin"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member1", "perfil_gavriilovich"),
       name=Name(given="Перфил", surname="Мялин", aliases=["Порфирий", "Дюдяев", "Мелин", "Емельянович"]),
       reject=[Reject(Birth(Date(1808, 2, 11)))])

# ai: Вторая жена Перфила Гавриловича; первая, Матрона Егоровна, умерла в октябре 1833 года. В 1840
# ai: году (мужская № 6) муж записан «Дюдяевым».
person("fekla_efremovna_mjalina",
       mention("r1:Журавкино/12-1-1385/1834/household/61/member9", "fekla"),
       mention("r1:Журавкино/57-6-172/1837/birth/f14/mother", "fekla_efremovna_mjalina"),
       mention("r1:Журавкино/57-1-406/1840/birth/m6/mother", "fekla_efremovna_djudjaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/f29/mother", "fekla_efremovna_melina"),
       mention("r1:Журавкино/12-1-1767/1850/household/69/member4", "fekla_efremovna"),
       name=Name(aliases=["Мелина", "Дюдяева"]))

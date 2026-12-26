# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

# ai: Дочь Артемия Ильича и Евфросинии Егоровны, родилась 12.05.1845 (женская № 13); в этой записи
# ai: семья названа Абрамкиными. В ревизии 1850 года (двор 5) она записана с родителями.
person("glikerija_artemievna_kemaeva",
       mention("r1:Журавкино/57-1-413/1845/birth/f13/child", "glikerija_artemievna_abramkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/5/member7", "glikerija_artemievna_kemaeva"),
       name=Name(maiden="Кемаева", aliases=["Абрамкина"]))

person("evdokija_efimovna_rs34_1850",
       mention("r1:Журавкино/57-6-225/1841/birth/f7/child", "evdokija_efimovna_kemaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/34/member8", "evdokija_efimovna"))

person("efim_nestorovich_kemaev",
       mention("r1:Журавкино/627-298-32/1796/birth/m6/child", "efim_nestorovich"),
       mention("r1:Журавкино/57-1-393/1814/marriage/7/groom", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m4/father", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-96/1818/death/m16/relative1", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/7/witness1", "efim_nestorovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f9/father", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m17/relative1", "efim_nestorovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/6/witness1", "efim_nestorovich"),
       mention("r1:Журавкино/57-1-400/1828/death/f12/relative1", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m26/godfather", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m28/father", "efim_nestorovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m7/relative1", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f2/godfather", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f12/father", "efim_nestorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/31/member6", "efim_nestorovich"),
       mention("r1:Журавкино/57-1-404/1835/death/f14/relative1", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-168/1836/death/f13/relative1", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/9/groom", "efim_nestorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m16/father", "efim_nestorovich_kemaev"),
       mention("r1:Журавкино/57-6-181/1838/death/m23/relative1", "efim_nestorovich_nesterkin"),
       mention("r1:Журавкино/57-1-406/1840/death/f4/relative1", "efim_nestorovich_kemaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/f7/father", "efim_nestorovich_kemaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/34/member2", "efim_nestorovich"),
       name=Name(surname="Кемаев", aliases=["Нестеркин"]))

person("ilja_avraamovich_kemaev",
       mention("r1:Журавкино/12-1-229/1795/household/49/member9", "ilja_avraamovich"),
       mention("r1:Журавкино/1049-10-90/1800/marriage/6/groom", "ilja_avraamovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m13/godfather", "ilja_avraamovich"),
       mention("r1:Журавкино/57-6-68/1809/death/m10/relative1", "ilja_avraamovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m7/father", "ilja_avraamovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m9/father", "ilja_avraamovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m6/godfather", "ilja_avraamovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m2/godfather", "ilja_avraamovich"),
       mention("r1:Журавкино/57-1-395/1817/death/m3/relative1", "ilja_avraamovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m9/father", "ilja_avraamovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f3/father", "ilja_avraamovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m10/father", "ilja_avraamovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/5/witness2", "ilja_avraamovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/6/witness2", "ilja_avraamovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member2", "ilja_avraamovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/5/member1", "ilja_avraamovich_kemaev"))

person("ivan_gavriilovich_kemaev",
       mention("r1:Журавкино/57-1-391/1810/birth/m18/child", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m14/father", "ivan_gavriilovich_kemaev"))

person("roman_ilich_kemaev",
       mention("r1:Журавкино/57-6-79а/1812/birth/m9/child", "roman_ilich"),
       mention("r1:Журавкино/57-6-153/1833/marriage/2/groom", "roman_ilich"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member9", "roman_ilich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m24/father", "roman_ilich_bezpalov"),
       mention("r1:Журавкино/57-1-405/1839/death/m5/relative1", "roman_ilich_bezpalov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m15/father", "roman_ilich_bezpalov"),
       mention("r1:Журавкино/57-1-416/1846/birth/m27/father", "roman_ilich_bezpalov"),
       mention("r1:Журавкино/12-1-1767/1850/household/5/member4", "roman_ilich_kemaev"),
       name=Name(surname="Кемаев", aliases=["Безпалов"]),
       reject=[Reject(Birth(Date(1812, 11, 19)))])

person("ksenija_vasilevna_kemaeva",
       mention("r1:Журавкино/57-6-153/1833/marriage/2/bride", "ksenija_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member10", "ksenija"),
       mention("r1:Журавкино/57-6-172/1837/birth/m24/mother", "ksenija_vasilevna_bezpalova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m15/mother", "ksenija_vasilevna_bezpalova"),
       mention("r1:Журавкино/57-1-416/1846/birth/m27/mother", "ksenija_vasilevna_bezpalova"),
       mention("r1:Журавкино/12-1-1767/1850/household/5/member8", "akilina_vasilevna_kemaeva"),
       name=Name(surname="Кемаева", aliases=["Безпалова", "Акилина"]))

person("evdokija_filippovna_kemaeva",
       mention("r1:Журавкино/12-1-1385/1834/household/81/member6", "evdokija"),
       mention("r1:Журавкино/57-6-168/1836/death/f5/relative1", "evdokija_mihajlovna"),
       mention("r1:Журавкино/57-6-168/1836/marriage/9/bride", "evdokija_feofilaktovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m16/mother", "evdokija_filippovna_kemaeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/f7/mother", "evdokija_filippovna_kemaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/34/member6", "evdokija_filippovna"),
       reject=[Reject(Name(patronymic="Феофилактовна")), Reject(Name(patronymic="Михайловна"))])

person("ivan_efimovich_kemaev",
       mention("r1:Журавкино/57-6-172/1837/birth/m16/child", "ivan_efimovich_kemaev"),
       mention("r1:Журавкино/57-6-181/1838/death/m23/deceased", "ivan_efimovich_nesterkin"),
       name=Name(aliases=["Нестеркин"]))

# ai: Кемаев. С 1838 по 1848 год его писали и Безпаловым, как и брата Романа, а в 1845-м —
# ai: Абрамкиным, по деду Авраму. Это одна семья: Гликерия, рождённая в 1845 году у Артемия
# ai: Абрамкина (женская № 13), в ревизии 1850 года (двор 5) записана с родителями у Кемаевых под
# ai: именем «Лукерья».
person("artemij_ilich",
       mention("r1:Журавкино/57-1-391/1810/birth/m7/child", "artemij_ilich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f48/father", "artemij_ilich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m32/father", "artemij_ilich"),
       mention("r1:Журавкино/57-6-153/1833/death/m6/relative1", "artemij_ilich"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member6", "artemij_ilich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f31/father", "artemij_ilich_bezpalov"),
       mention("r1:Журавкино/57-1-405/1839/death/f1/relative1", "artemij_ilich_bezpalov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f24/father", "artemij_ilich_bezpalov"),
       mention("r1:Журавкино/57-1-413/1845/birth/f13/father", "artemij_ilich_abramkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/5/member2", "artemij_ilich_kemaev"),
       name=Name(surname="Кемаев", aliases=["Безпалов", "Абрамкин"]))

# ai: Жена Артемия Ильича Кемаева. Семью писали также Безпаловыми и Абрамкиными: Гликерия, рождённая
# ai: в 1845 году у Абрамкиных (женская № 13), в ревизии 1850 года (двор 5) записана с родителями у
# ai: Кемаевых под именем «Лукерья».
person("efrosinija_egorovna",
       mention("r1:Журавкино/57-6-148/1832/birth/m32/mother", "efrosinija_egorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/5/member7", "efrosinija"),
       mention("r1:Журавкино/57-6-181/1838/birth/f31/mother", "efrosinija_egorovna_bezpalova"),
       mention("r1:Журавкино/57-1-409/1842/birth/f24/mother", "efrosinija_egorovna_bezpalova"),
       mention("r1:Журавкино/57-1-413/1845/birth/f13/mother", "efrosinija_egorovna_abramkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/5/member6", "efrosinija_egorovna_kemaeva"),
       name=Name(surname="Кемаева", aliases=["Безпалова", "Абрамкина"]))

# ai: Трижды крестила у Льва Игнатьевича Деняпина и Прасковьи Семёновны вместе с Антоном Егоровичем
# ai: Рудаевым, по отчеству, видимо, братом: 1835 (мужская № 10), 1838 (женская № 17) и 1841 годы.
person("matrona_egorovna_4",
       mention("r1:Журавкино/57-1-404/1835/birth/m10/godmother", "matrona_egorovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f17/godmother", "matrona_egorovna"),
       mention("r1:Журавкино/57-6-225/1841/birth/f8/godmother", "matrona_egorovna_kemaeva"))

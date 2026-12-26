# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Сын Егора Филиппова, венчан в 1840 году (№ 4) с Прасковьей Фёдоровной из Каргашина. По ревизии
# ai: 1850 года (двор 54) умер в 1847-м; там же записан их сын Антон, родившийся в 1842 году
# ai: (мужская № 31).
person("onisim_egorovich",
       mention("r1:Журавкино/57-1-395/1817/birth/m7/child", "onisim_egorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member3", "onisim_egorovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/4/groom", "onisim_egorovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m31/father", "onisim_egorovich_belugin"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member10", "onisim_egorovich"))

# ai: Из Каргашина, дочь Фёдора Михайлова; венчана 15.02.1840 (№ 4), 20 лет. В записи 1842 года
# ai: (мужская № 31) отчество «Федотовна» — описка.
person("praskovja_fedorovna_belugina",
       mention("r1:Журавкино/57-1-406/1840/marriage/4/bride", "praskovja_fedorovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m31/mother", "praskovja_fedotovna_belugina"),
       name=Name(patronymic="Федоровна", aliases=["Федотовна"]))

# ai: Родился 1.12.1842 (мужская № 31): та же дата стоит и в ревизии 1850 года (двор 54).
person("anton_onisimovich_belugin",
       mention("r1:Журавкино/57-1-409/1842/birth/m31/child", "anton_onisimovich_belugin"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member11", "anton_onisimovich"))

# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("irina_andreevna_pjanzina",
       mention("r1:Журавкино/57-1-406/1840/marriage/10/bride", "irina_andreevna_pjanzina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f2/mother", "irina_andreevna_tishkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member17", "irina_feoktistovna"),
       name=Name(aliases=["Феоктистовна"]))

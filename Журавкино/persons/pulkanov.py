# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Date, Death, Known, Name, Residence, mention, person

person("agrippina_ignatievna_bulaeva",
       mention("r1:Журавкино/12-1-1767/1850/household/8/member4", "agrippina_ignatievna"),
       name=Name(surname="Пульканова"),
       known=[Known(Name(maiden="Булаева"), Residence("Пичевка"))],
       fixed=[Death(Date(1905, range='between', end_year=1914))])

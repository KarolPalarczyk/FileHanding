employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'
job_title = 'Software Engineer'


#zagnieżdżamy dwa pliki otwarte
with open(employees_file) as src: #otwiera program do czytania w tymaczsowej zmiennej src
    with open(position_file, 'w') as dst: #otwiera lub tworzy software_engineer do zapisu jako tymaczasowa zmiena dst
        for line in src: #bierze linie z pliku ze wszystkimi pracownikam
            if job_title in line: #sprawdza czy w tej linicje znajduje siętekst software engineer
                dst.write(line)
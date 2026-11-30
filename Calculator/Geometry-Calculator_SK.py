import math


while True:
    vypocitanie=input("Čo chceš vypočítať (obsah/obvod/objem/povrch)?: ").lower()
    if vypocitanie=="obsah":
        Obsah=input("Obsah čoho chceš vypočítať?:").lower()
        Obsah = Obsah.replace("á", "a").replace("ä", "a").replace("č", "c").replace("ď", "d").replace("é", "e").replace("í", "i").replace("ĺ", "l").replace("ľ", "l").replace("ň", "n").replace("ó", "o").replace("ô", "o").replace("ŕ", "r").replace("š", "s").replace("ť", "t").replace("ú", "u").replace("ý", "y").replace("ž", "z")
        if Obsah=="stvorec":
            strana_štvorec=float(input("Ako dlhá je strana daného štvorca? (cm): "))
            print("Obsah tohto štvorca je:", strana_štvorec * strana_štvorec, "cm².")
        elif Obsah=="obdlznik":
            strana_obdĺžnik=float(input("Ako dlhá je prvá strana daného obdĺžnika? (cm): "))
            strana_obdĺžnik2=float(input("Ako dlhá je druhá strana daného obdĺžnika? (cm): "))
            print("Obsah tohto obdĺžnika je:", strana_obdĺžnik * strana_obdĺžnik2, "cm².")
        elif Obsah=="kruh":
            polomer_kruh=float(input("Aký dlhý je polomer kruhu? (cm): "))
            print("Obsah tohto kruhu je",math.pi*polomer_kruh*polomer_kruh,"cm².")
        elif Obsah=="trojuholnik":
            strana_trojuholník=float(input("Aká dlhá je strana tohto trojuholníka: (cm): "))
            vyska_trojuholníka=float(input("Aká dlhá je výška na danú stranu? (cm)."))
            print("Obsah tohto trojuholníka je:", strana_trojuholník * vyska_trojuholníka /2, "cm².")
        elif Obsah=="rovnobeznik":
            strana_rovnobežníka=float(input("Aká dlhá je strana tohto rovnobežníka: (cm): "))
            vyska_rovnobežníka=float(input("Aká dlhá je výška na danú stranu? (cm)."))
            print("Obsah tohto rovnobežníka je:", strana_rovnobežníka * vyska_rovnobežníka, "cm².")
        elif Obsah=="lichobeznik":
            zakladna_lichobeznik=float(input("Ako dlhá je prvá základňa daného lichobežníka? (cm): "))
            zakladna_lichobeznik2=float(input("Ako dlhá je druhá základňa daného lichobežníka? (cm): "))
            vyska_lichobeznika=float(input("Aká dlhá je výška lichobežníka? (cm)."))
            print("Obsah tohto lichobežníka je:", ((zakladna_lichobeznik+zakladna_lichobeznik2)*vyska_lichobeznika)/2, "cm².")
        else:
            print("Tento útvar nemôžem vypočítať.")

    elif vypocitanie=="obvod":
        Obvod=input("Obvod čoho chceš vypočítať?:").lower()
        Obvod = Obvod.replace("á", "a").replace("ä", "a").replace("č", "c").replace("ď", "d").replace("é", "e").replace("í", "i").replace("ĺ", "l").replace("ľ", "l").replace("ň", "n").replace("ó", "o").replace("ô", "o").replace("ŕ", "r").replace("š", "s").replace("ť", "t").replace("ú", "u").replace("ý", "y").replace("ž", "z")
        if Obvod=="stvorec":
            strana_štvorec=float(input("Ako dlhá je strana daného štvorca? (cm): "))
            print("Obvod tohto štvorca je:", strana_štvorec * 4, "cm.")
        elif Obvod=="obdlznik":
            strana_obdĺžnik=float(input("Ako dlhá je prvá strana daného obdĺžnika? (cm): "))
            strana_obdĺžnik2=float(input("Ako dlhá je druhá strana daného obdĺžnika? (cm): "))
            print("Obvod tohto obdĺžnika je:", 2*(strana_obdĺžnik + strana_obdĺžnik2), "cm.")
        elif Obvod=="kruh":
            polomer_kruh=float(input("Aký dlhý je polomer kruhu? (cm): "))
            print("Obvod tohto kruhu je",2*math.pi*polomer_kruh,"cm.")
        elif Obvod=="trojuholnik":
            strana_trojuholník=float(input("Aká dlhá je strana tohto trojuholníka: (cm): "))
            strana_trojuholník2=float(input("Aká dlhá je druhá strana tohto trojuholníka: (cm): "))
            strana_trojuholník3=float(input("Aká dlhá je tretia strana tohto trojuholníka: (cm): "))
            print("Obvod tohto trojuholníka je:", strana_trojuholník+strana_trojuholník2+strana_trojuholník3, "cm.")
        elif Obvod=="rovnobeznik":
            strana_rovnobeznik=float(input("Ako dlhá je prvá strana daného rovnobežníka? (cm): "))
            strana_rovnobeznik2=float(input("Ako dlhá je druhá strana daného rovnobežníka? (cm): "))
            print("Obvod tohto rovnobežníka je:", 2*(strana_rovnobeznik + strana_rovnobeznik2), "cm.")
        elif Obvod=="lichobeznik":
            strana_lichobeznik=float(input("Ako dlhá je prvá strana daného lichobežníka? (cm): "))
            strana_lichobeznik2=float(input("Ako dlhá je druhá strana daného lichobežníka? (cm): "))
            strana_lichobeznik3=float(input("Ako dlhá je tretia strana daného lichobežníka? (cm): "))
            strana_lichobeznik4=float(input("Ako dlhá je štvrtá strana daného lichobežníka? (cm): "))
            print("Obvod tohto lichobežníka je:", strana_lichobeznik + strana_lichobeznik2 + strana_lichobeznik3 + strana_lichobeznik4, "cm.")
        else:
            print("Tento útvar nemôžem vypočítať.")

    elif vypocitanie=="objem":
        Objem=input("Objem čoho chceš vypočítať?:").lower()
        Objem = Objem.replace("á", "a").replace("ä", "a").replace("č", "c").replace("ď", "d").replace("é", "e").replace("í", "i").replace("ĺ", "l").replace("ľ", "l").replace("ň", "n").replace("ó", "o").replace("ô", "o").replace("ŕ", "r").replace("š", "s").replace("ť", "t").replace("ú", "u").replace("ý", "y").replace("ž", "z")
        if Objem=="kocka":
            hrana_kocka=float(input("Ako dlhá je hrana danej kocky? (cm): "))
            print("Objem tejto kocky je:", hrana_kocka*hrana_kocka*hrana_kocka, "cm³.")
        elif Objem=="kvader":
            hrana_kvader=float(input("Aká dlhá je hrana tohto kvádra? (cm): "))
            hrana_kvader2=float(input("Aká dlhá je druhá hrana tohto kvádra? (cm): "))
            hrana_kvader3=float(input("Aká dlhá je tretia hrana tohto kvádra? (cm): "))
            print("Objem tohto kvádra je:",hrana_kvader*hrana_kvader2*hrana_kvader3 , "cm³.")
        elif Objem=="gula":
            polomer_gula=float(input("Aký dlhý je polomer guľe? (cm): "))
            print("Objem tejto guľe je",(4*math.pi*polomer_gula*polomer_gula*polomer_gula)/3,"cm³.")
        elif Objem=="valec":
            polomer_valec=float(input("Aký dlhý je polomer podstavy valca? (cm): "))
            vyska_valec=float(input("Aký vysoký je valec? (cm) "))
            print("Objem tohto valca je",math.pi*polomer_valec*polomer_valec*vyska_valec,"cm³.")
        elif Objem=="ihlan":
            hrana_ihlan=float(input("Ako dlhá je hrana daného ihlanu? (Ak má štvorcovú podstavu)(cm): "))
            vyska_ihlan=float(input("Aký vysoký je ihlan? (cm): "))
            print("Objem tohto ihlanu je:",(hrana_ihlan*hrana_ihlan*vyska_ihlan)/3,"cm³.")
        elif Objem=="kuzel":
            vyska_kuzel=float(input("Aký vysoký je kužel? (cm): "))
            polomer_kuzel=float(input("Aký je polomer podstavy tohto kužeľa? (cm)"))
            print("Objem tohto kuželu je", (math.pi*polomer_kuzel*polomer_kuzel*vyska_kuzel)/3,"cm³.")
        else:
            print("Tento útvar nemôžem vypočítať.")

    elif vypocitanie=="povrch":
        Povrch=input("Povrch čoho chceš vypočítať?:").lower()
        Povrch= Povrch.replace("á", "a").replace("ä", "a").replace("č", "c").replace("ď", "d").replace("é", "e").replace("í", "i").replace("ĺ", "l").replace("ľ", "l").replace("ň", "n").replace("ó", "o").replace("ô", "o").replace("ŕ", "r").replace("š", "s").replace("ť", "t").replace("ú", "u").replace("ý", "y").replace("ž", "z")
        if Povrch=="kocka":
            hrana_kocka=float(input("Ako dlhá je hrana danej kocky? (cm): "))
            print("Povrch tejto kocky je:", 6*hrana_kocka*hrana_kocka, "cm².")
        elif Povrch=="kvader":
            hrana_kvader=float(input("Aká dlhá je hrana tohto kvádra? (cm): "))
            hrana_kvader2=float(input("Aká dlhá je druhá hrana tohto kvádra? (cm): "))
            hrana_kvader3=float(input("Aká dlhá je tretia hrana tohto kvádra? (cm): "))
            print("Povrch tohto kvádra je:",2*(hrana_kvader*hrana_kvader2+hrana_kvader2*hrana_kvader3+hrana_kvader*hrana_kvader3) , "cm².")
        elif Povrch=="gula":
            polomer_gula=float(input("Aký dlhý je polomer guľe? (cm): "))
            print("Povrch tejto guľe je",4*math.pi*polomer_gula*polomer_gula,"cm².")
        elif Povrch=="valec":
            polomer_valec=float(input("Aký dlhý je polomer podstavy valca? (cm): "))
            vyska_valec=float(input("Aký vysoký je valec? (cm): "))
            print("Povrch tohto valca je:",2*math.pi*polomer_valec*polomer_valec+2*math.pi*polomer_valec*vyska_valec,"cm².")
        elif Povrch=="ihlan":
            hrana_ihlan=float(input("Ako dlhá je hrana daného ihlanu? (cm): "))
            vyska_bocnej_steny=float(input("Aká je výška bočnej steny? (cm): "))
            print("Povrch tohto ihlana je:",hrana_ihlan**2+2*hrana_ihlan*vyska_bocnej_steny,"cm².")
        elif Povrch=="kuzel":
            vyska_kuzel=float(input("Aký vysoký je kužel? (cm): "))
            polomer_kuzel=float(input("Aký je polomer podstavy tohto kužeľa? (cm)"))
            print("Povrch tohto kuželu je",math.pi*polomer_kuzel*(polomer_kuzel+(polomer_kuzel**2 + vyska_kuzel**2)**0.5),"cm².")
        else:
            print("Tento útvar nemôžem vypočítať.")

    else:
        print("Toto nemôžem vypočítať.")

    pokracovat = input("Chceš počítať znova? (áno/nie): ").lower()
    pokracovat= pokracovat.replace("á", "a").replace("ä", "a").replace("č", "c").replace("ď", "d").replace("é", "e").replace("í", "i").replace("ĺ", "l").replace("ľ", "l").replace("ň", "n").replace("ó", "o").replace("ô", "o").replace("ŕ", "r").replace("š", "s").replace("ť", "t").replace("ú", "u").replace("ý", "y").replace("ž", "z")

    if pokracovat == "nie":
        print("Čau!")
        break

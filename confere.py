#!/usr/bin/env python3
"""confere: o teste escondido do Claude Desktop (dezembro/2026) deixou rastro neste computador?

  python3 confere.py                     procura nas pastas do aplicativo
  python3 confere.py --pasta CAMINHO     procura numa pasta que você indicar (pode repetir)
  python3 confere.py --lang en|es        resposta em inglês ou espanhol
  python3 confere.py --json              resposta para outro programa ler

Só lê arquivos. Não usa rede, não muda nada, não mostra títulos de conversa, conta nem chave.
Só biblioteca padrão (Python 3.9+). Saída: 0 = achou rastro; 1 = procurou e não achou; 2 = não deu para conferir.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

# O que cada registro significa (fontes no README: LayoutXML, LiteLoaderCC e a página oficial da Anthropic)
REGISTROS = {"umber-finch.json": 1, "umber-finch-2.json": 2, "umber-finch-3.json": 3}
LINHA = re.compile(rb"\[umber-finch\][^\n]{0,80}worker forked")
OUTRA = re.compile(rb"\[(?!umber-finch\])[\w-]{2,40}\][^\n]{0,80}worker forked")
SIFT = (b"s-cdn.anthropic.com", b"hexagon-cdn.com", b"siftscience.com")
TETO = 64 * 1024 * 1024  # lê no máximo 64 MB de cada arquivo

T = {
    "titulo": {"pt": "CLAUDE DESKTOP: RASTRO DO TESTE DE DEZEMBRO/2026", "en": "CLAUDE DESKTOP: TRACES OF THE DECEMBER 2026 TEST", "es": "CLAUDE DESKTOP: RASTRO DE LA PRUEBA DE DICIEMBRE DE 2026"},
    "sem_app": {"pt": "NÃO DEU PARA CONFERIR. Não achei a pasta do Claude Desktop neste computador. Se você só usa no navegador, no celular ou no terminal, esta conferência não se aplica.",
                "en": "COULD NOT CHECK. I didn't find the Claude Desktop folder on this computer. If you only use the browser, the phone or the terminal, this check doesn't apply.",
                "es": "NO SE PUDO COMPROBAR. No encontré la carpeta de Claude Desktop en este equipo. Si solo lo usas en el navegador, el móvil o la terminal, esta comprobación no se aplica."},
    "u0": {"pt": "NENHUM RASTRO", "en": "NO TRACE", "es": "NINGÚN RASTRO"},
    "u1": {"pt": "O APLICATIVO PEDIU PERMISSÃO ao servidor para fazer o teste. Sozinho, isso não prova que o teste rodou.",
           "en": "THE APP ASKED FOR PERMISSION. It asked the server if it could run the test. On its own, this doesn't prove the test ran.",
           "es": "LA APLICACIÓN PIDIÓ PERMISO al servidor para hacer la prueba. Por sí solo, no demuestra que se ejecutó."},
    "u2": {"pt": "O TESTE FOI ATIVADO. Não há registro de relatório aceito pelo servidor.",
           "en": "THE TEST WAS ACTIVATED. There is no record of a report accepted by the server.",
           "es": "LA PRUEBA SE ACTIVÓ. No hay registro de un informe aceptado por el servidor."},
    "u3": {"pt": "O TESTE RODOU: há registro de relatório aceito pelo servidor. Não dá para saber daqui o que estava nele.",
           "en": "THE TEST RAN: there is a record of a report accepted by the server. What was in it can't be known from here.",
           "es": "LA PRUEBA SE EJECUTÓ: hay registro de un informe aceptado por el servidor. Desde aquí no se puede saber qué contenía."},
    "log_bom": {"pt": "Os registros do aplicativo cobrem parte de 15 a 27/12 e mostram outros ajudantes abrindo, mas não este: provavelmente não rodou nesse trecho.",
                "en": "The app logs cover part of December 15 to 27 and show other helpers starting, but not this one: it probably didn't run in that stretch.",
                "es": "Los registros cubren parte del 15 al 27 de diciembre y muestran otros ayudantes, pero no este: probablemente no se ejecutó en ese tramo."},
    "log_ruim": {"pt": "Os registros do aplicativo não cobrem de 15 a 27/12 ou já foram apagados. Não achar nada NÃO prova que nada aconteceu.",
                 "en": "The app logs don't cover December 15 to 27 or were already deleted. Finding nothing does NOT prove nothing happened.",
                 "es": "Los registros no cubren del 15 al 27 de diciembre o ya se borraron. No encontrar nada NO demuestra que no pasó nada."},
    "s0": {"pt": "nenhum sinal no que ainda está guardado (o aplicativo apaga o cache com o tempo)", "en": "no sign in what is still stored (the app clears its cache over time)", "es": "ninguna señal en lo que sigue guardado (la aplicación borra el caché con el tiempo)"},
    "s1": {"pt": "um endereço ligado à Sift aparece em {n} arquivo(s) do cache. Sozinho, isso não confirma que houve envio nem mostra títulos.",
           "en": "an address linked to Sift appears in {n} cache file(s). On its own, this doesn't confirm anything was sent or show any titles.",
           "es": "una dirección vinculada a Sift aparece en {n} archivo(s) del caché. Por sí solo, esto no confirma que hubo envío ni muestra títulos."},
    "s2": {"pt": "não deu para conferir: não há cache guardado ou ele não pôde ser lido. Se o Claude está aberto, feche por completo e rode de novo.", "en": "could not check: there is no stored cache or it could not be read. If Claude is open, quit it completely and run again.", "es": "no se pudo comprobar: no hay caché guardado o no se pudo leer. Si Claude está abierto, ciérralo por completo y vuelve a ejecutar."},
    "ilegivel": {"pt": "{n} arquivo(s) não puderam ser lidos. Feche o Claude por completo e rode de novo.", "en": "{n} file(s) could not be read. Quit Claude completely and run again.", "es": "{n} archivo(s) no se pudieron leer. Cierra Claude por completo y vuelve a ejecutar."},
    "fazer": {"pt": "O que fazer: atualize o Claude Desktop, feche e abra de novo. Quer guardar prova? Copie este resultado antes de desinstalar. Computador da empresa: fale com o TI.",
              "en": "What to do: update Claude Desktop, quit and reopen it. Want to keep evidence? Save this result before uninstalling. Work computer: talk to IT.",
              "es": "Qué hacer: actualiza Claude Desktop, ciérralo y vuelve a abrirlo. ¿Quieres guardar prueba? Copia este resultado antes de desinstalar. Equipo del trabajo: habla con TI."},
}


def pastas_padrao(amb=os.environ, sistema=sys.platform, casa=None):
    """(pastas de dados, pastas de log) do Claude Desktop em cada sistema."""
    casa = Path(casa or Path.home())
    if sistema == "darwin":
        return [casa / "Library/Application Support/Claude"], [casa / "Library/Logs/Claude"]
    if sistema.startswith("win"):
        local = Path(amb.get("LOCALAPPDATA") or casa / "AppData/Local")
        roam = Path(amb.get("APPDATA") or casa / "AppData/Roaming")
        dados = [local / "Claude-Data", roam / "Claude"]
        pac = local / "Packages"
        if pac.is_dir():
            for p in sorted(pac.glob("*Claude*")):
                dados += [p / "LocalCache/Roaming/Claude", p / "LocalCache/Local/Claude-Data"]
        return dados, [d / "logs" for d in dados]
    cfg = Path(amb.get("XDG_CONFIG_HOME") or casa / ".config") / "Claude"
    return [cfg], [cfg / "logs"]


def le(p, erros):
    try:
        with open(p, "rb") as f:
            return f.read(TETO)
    except OSError:
        erros.append(p.name)
        return b""


def confere(dados, logs):
    dados = [p for p in dados if p.is_dir()]
    logs = [p for p in logs if p.is_dir()]
    r = {"app": bool(dados), "nivel": 0, "registros": [], "log_cobre": False, "sift": None, "ilegiveis": 0}
    if not dados:
        return r
    erros = []
    for d in dados:
        for nome, nivel in REGISTROS.items():
            p = d / nome
            if p.is_file():
                r["nivel"] = max(r["nivel"], nivel)
                r["registros"].append({"arquivo": nome, "data": datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d %H:%M")})
    for d in logs:
        for p in sorted(x for x in d.rglob("*") if x.is_file() and ".log" in x.name):
            t = le(p, erros)
            if LINHA.search(t):
                r["nivel"] = max(r["nivel"], 2)
                r["registros"].append({"arquivo": p.name, "data": "log"})
            for linha in t.splitlines():
                if OUTRA.search(linha) and re.match(rb"\W{0,2}2026-12-(1[5-9]|2[0-7])", linha):
                    r["log_cobre"] = True
                    break
    caches = [c for d in dados for c in (d / "Cache/Cache_Data", d / "Cache") if c.is_dir()]
    if caches:
        vistos, n, ruim = set(), 0, []
        for c in caches:
            for p in c.rglob("*"):
                if p.is_file() and p not in vistos:
                    vistos.add(p)
                    t = le(p, ruim)
                    n += any(s in t for s in SIFT)
        r["sift"] = None if ruim and not n else n
    r["ilegiveis"] = len(erros)
    return r


def mostra(r, lang):
    t = lambda k, **v: T[k][lang].format(**v)
    print(t("titulo"), "\n")
    if not r["app"]:
        print(t("sem_app"))
        return
    print("UMBER FINCH:", t(f"u{r['nivel']}"))
    for x in r["registros"]:
        print(f"   {x['arquivo']}  ({x['data']})")
    if r["nivel"] == 0:
        print("  ", t("log_bom" if r["log_cobre"] else "log_ruim"))
    if r["ilegiveis"]:
        print("  ", t("ilegivel", n=r["ilegiveis"]))
    print("\nSIFT:", t("s2") if r["sift"] is None else t("s1", n=r["sift"]) if r["sift"] else t("s0"))
    print("\n" + t("fazer"))


def principal(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--pasta", action="append", type=Path, help="pasta de dados do Claude Desktop")
    a.add_argument("--lang", choices=("pt", "en", "es"), default="pt")
    a.add_argument("--json", action="store_true")
    o = a.parse_args(argv)
    dados, logs = (o.pasta, [p / "logs" for p in o.pasta]) if o.pasta else pastas_padrao()
    r = confere(dados, logs)
    print(json.dumps(r, ensure_ascii=False, indent=1)) if o.json else mostra(r, o.lang)
    if not r["app"]:
        return 2
    if r["nivel"] or r["sift"]:
        return 0
    return 2 if r["ilegiveis"] or r["sift"] is None else 1


if __name__ == "__main__":
    sys.exit(principal())

#!/usr/bin/env python3
"""Mostra consultas DNS recebidas no jumpbox da sala Operation Reroute."""

import socket
import struct


def question_name(packet: bytes) -> tuple[str, int]:
    offset = 12
    labels = []
    while True:
        if offset >= len(packet):
            raise ValueError("consulta DNS truncada")
        size = packet[offset]
        offset += 1
        if size == 0:
            break
        if size & 0xC0:
            raise ValueError("nome comprimido não esperado na pergunta")
        labels.append(packet[offset : offset + size].decode("ascii", "replace"))
        offset += size
    if offset + 4 > len(packet):
        raise ValueError("tipo/classe ausentes")
    return ".".join(labels), offset + 4


with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as listener:
    listener.bind(("0.0.0.0", 53))
    print("Aguardando consultas em UDP/53...", flush=True)
    while True:
        packet, address = listener.recvfrom(4096)
        try:
            name, end = question_name(packet)
        except ValueError as exc:
            print(f"{address[0]}: pacote ignorado: {exc}", flush=True)
            continue
        qtype = struct.unpack("!H", packet[end - 4 : end - 2])[0]
        print(f"{address[0]}  tipo={qtype}  consulta={name}", flush=True)
        # Resposta NXDOMAIN com a mesma pergunta: basta para registrar o nome.
        response = packet[:2] + b"\x81\x83" + b"\x00\x01" + b"\x00\x00" * 3 + packet[12:end]
        listener.sendto(response, address)

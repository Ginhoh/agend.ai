import os
import socket
# FORÇAR A UTILIZAR O IPV4
if os.getenv("FORCAR_IPV4", "1") == "1":
    _original = socket.getaddrinfo

    def _so_ipv4(host, port, family=0, type=0, proto=0, flags=0):
        return _original(host, port, socket.AF_INET, type, proto, flags)

    socket.getaddrinfo = _so_ipv4
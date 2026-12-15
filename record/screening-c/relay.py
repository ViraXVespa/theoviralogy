"""Local CONNECT relay: Chromium -> 127.0.0.1:18080 -> egress proxy -> origin.
Transparent plumbing only; all content is fetched live from the origin."""
import asyncio, os, base64, sys
from urllib.parse import urlparse

ENV = urlparse(os.environ["https_proxy"])
UP_HOST, UP_PORT = ENV.hostname, ENV.port
AUTH = base64.b64encode(f"{ENV.username}:{ENV.password}".encode()).decode()

async def pipe(r, w):
    try:
        while True:
            data = await r.read(65536)
            if not data:
                break
            w.write(data)
            await w.drain()
    except Exception:
        pass
    finally:
        try:
            w.close()
        except Exception:
            pass

async def handle(cr, cw):
    try:
        line = await cr.readline()
        if not line:
            cw.close(); return
        parts = line.decode("latin1").strip().split(" ")
        method = parts[0].upper()
        # read headers
        headers = b""
        while True:
            h = await cr.readline()
            if h in (b"\r\n", b"\n", b""):
                break
            headers += h
        if method == "CONNECT":
            target = parts[1]
            ur, uw = await asyncio.open_connection(UP_HOST, UP_PORT)
            req = (f"CONNECT {target} HTTP/1.1\r\nHost: {target}\r\n"
                   f"Proxy-Authorization: Basic {AUTH}\r\n"
                   f"Proxy-Connection: keep-alive\r\n\r\n").encode()
            uw.write(req)
            await uw.drain()
            resp = await ur.readline()
            # consume any remaining response headers
            while True:
                h = await ur.readline()
                if h in (b"\r\n", b"\n", b""):
                    break
            if b"200" not in resp:
                cw.write(b"HTTP/1.1 502 Bad Gateway\r\n\r\n")
                await cw.drain(); cw.close()
                ur.close() if hasattr(ur, 'close') else None
                uw.close()
                return
            cw.write(b"HTTP/1.1 200 Connection Established\r\n\r\n")
            await cw.drain()
            await asyncio.gather(pipe(cr, uw), pipe(ur, cw))
        else:
            # plain HTTP absolute-URI request: forward via egress proxy as-is
            ur, uw = await asyncio.open_connection(UP_HOST, UP_PORT)
            uw.write(line + f"Proxy-Authorization: Basic {AUTH}\r\n".encode() + headers + b"\r\n")
            await uw.drain()
            await asyncio.gather(pipe(cr, uw), pipe(ur, cw))
    except Exception as e:
        print("relay error:", e, file=sys.stderr)
        try:
            cw.close()
        except Exception:
            pass

async def main():
    srv = await asyncio.start_server(handle, "127.0.0.1", 18080)
    print("relay listening on 127.0.0.1:18080", flush=True)
    async with srv:
        await srv.serve_forever()

asyncio.run(main())

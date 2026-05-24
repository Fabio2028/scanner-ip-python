import subprocess

print("=== Scanner da Rede 'ip.x' ===")
print("\nEscaneando rede...\n")

for i in range(1, 255):

    ip = f"192.168.1.{i}"

    resultado = subprocess.run(
        ["ping", "-n", "1", "-w", "100", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=subprocess.CREATE_NO_WINDOW
    )

    if resultado.returncode == 0:
        print(f"[ATIVO] {ip}")

print("\nEscaneamento finalizado!")

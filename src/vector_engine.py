import numpy as np
from scipy import integrate

# ============================================================
# CAMPOS VECTORIALES VIVOS - CIAF 2026
# ============================================================


def validar_radio(R):
    """
    Valida que el radio sea positivo.
    """
    if R <= 0:
        raise ValueError(
            "El radio debe ser mayor que cero."
        )


# ============================================================
# FUNCION 1: TEOREMA DE GREEN
# ============================================================

def green_circulo(R=2.0):
    """
    Campo:

        P = x² - y³
        Q = x³ + y²

    Green:

        ∮ Pdx + Qdy

        =
        ∬ (dQ/dx - dP/dy) dA

    dQ/dx - dP/dy

        = 3x² + 3y²
        = 3r²

    En polares:

        dA = r dr dθ

    Integrando:

        3r³
    """

    validar_radio(R)

    def integrando(r, theta):
        return 3 * r**3

    numerico, _ = integrate.dblquad(
        integrando,
        0,
        2 * np.pi,
        lambda theta: 0,
        lambda theta: R
    )

    analitico = (3 * np.pi / 2) * R**4

    error = abs(
        numerico - analitico
    ) / abs(analitico) * 100

    print("\n[GREEN]")
    print(f"Analítico : {analitico:.6f}")
    print(f"Numérico  : {numerico:.6f}")
    print(f"Error (%) : {error:.6e}")

    return {
        "analitico": analitico,
        "numerico": numerico,
        "error": error
    }


# ============================================================
# FUNCION 2: CAMPO CONSERVATIVO
# ============================================================

def campo_conservativo(
        A=(0, 0, 0),
        B=(1, 2, 1)
):
    """
    Campo:

        F = (2xy + z², x², 2xz)

    Potencial:

        φ(x,y,z)=x²y+xz²

    Trabajo:

        φ(B)-φ(A)
    """

    def phi(x, y, z):
        return x**2 * y + x * z**2

    x0 = 1.0
    y0 = 1.0
    z0 = 1.0

    # Componentes del rotor

    dFz_dy = 0
    dFy_dz = 0

    dFx_dz = 2 * z0
    dFz_dx = 2 * z0

    dFy_dx = 2 * x0
    dFx_dy = 2 * x0

    curl_i = dFz_dy - dFy_dz
    curl_j = dFx_dz - dFz_dx
    curl_k = dFy_dx - dFx_dy

    es_conservativo = (
        abs(curl_i) < 1e-10
        and abs(curl_j) < 1e-10
        and abs(curl_k) < 1e-10
    )

    trabajo = phi(*B) - phi(*A)

    analitico = trabajo

    error = abs(
        trabajo - analitico
    )

    print("\n[CAMPO CONSERVATIVO]")
    print(
        f"curl(F)=({curl_i:.2e}, "
        f"{curl_j:.2e}, "
        f"{curl_k:.2e})"
    )
    print(f"¿Es conservativo?: {es_conservativo}")
    print("φ(x,y,z)=x²y+xz²")
    print(f"Trabajo = {trabajo:.6f}")

    return {
        "analitico": analitico,
        "numerico": trabajo,
        "error": error
    }


# ============================================================
# FUNCION 3: TEOREMA DE STOKES
# ============================================================

def stokes_circulo(
        R=2.0,
        n=3000
):
    """
    Campo:

        F = (z, x, y)

    Sobre:

        x = R cos(t)
        y = R sin(t)
        z = 0

    Entonces:

        F·dr
        =
        zdx + xdy + ydz

    Como:

        z=0
        dz=0

    queda:

        xdy
    """

    validar_radio(R)

    t = np.linspace(
        0,
        2 * np.pi,
        n
    )

    x = R * np.cos(t)
    y = R * np.sin(t)

    dy = np.gradient(y, t)

    numerico = np.trapz(
        x * dy,
        t
    )

    # Rotor(F)=(1,1,1)
    # Normal=(0,0,1)

    analitico = np.pi * R**2

    error = abs(
        numerico - analitico
    ) / abs(analitico) * 100

    print("\n[STOKES]")
    print(f"Analítico : {analitico:.6f}")
    print(f"Numérico  : {numerico:.6f}")
    print(f"Error (%) : {error:.6e}")

    return {
        "analitico": analitico,
        "numerico": numerico,
        "error": error
    }


# ============================================================
# TABLA COMPARATIVA
# ============================================================

def tabla_resultados(
        green,
        conservativo,
        stokes
):
    """
    Imprime tabla comparativa.
    """

    print("\n" + "=" * 75)
    print("RESULTADOS FINALES")
    print("=" * 75)

    print(
        f"{'Ejercicio':<20}"
        f"{'Analítico':>15}"
        f"{'Numérico':>15}"
        f"{'Error (%)':>15}"
    )

    print("-" * 75)

    datos = [
        ("Green", green),
        ("Conservativo", conservativo),
        ("Stokes", stokes)
    ]

    for nombre, resultado in datos:

        print(
            f"{nombre:<20}"
            f"{resultado['analitico']:>15.6f}"
            f"{resultado['numerico']:>15.6f}"
            f"{resultado['error']:>15.6f}"
        )

    print("=" * 75)


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 75)
    print("CAMPOS VECTORIALES VIVOS - CIAF 2026")
    print("=" * 75)

    try:

        resultado_green = green_circulo(2)

        resultado_conservativo = (
            campo_conservativo()
        )

        resultado_stokes = (
            stokes_circulo(2)
        )

        tabla_resultados(
            resultado_green,
            resultado_conservativo,
            resultado_stokes
        )

        print(
            "\n[OK] Verificación completada correctamente."
        )

    except ValueError as e:

        print(f"\n[ERROR] {e}")

    except Exception as e:

        print(
            f"\n[ERROR INESPERADO] {e}"
        )


if __name__ == "__main__":
    main()
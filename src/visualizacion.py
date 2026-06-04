import os
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# CREAR DIRECTORIO DE SALIDA
# ============================================================

os.makedirs(
    "output",
    exist_ok=True
)


# ============================================================
# FIGURA 1 - GREEN
# ============================================================

def figura_green():

    x = np.linspace(-2.5, 2.5, 25)
    y = np.linspace(-2.5, 2.5, 25)

    X, Y = np.meshgrid(x, y)

    U = X**2 - Y**3
    V = X**3 + Y**2

    magnitud = np.sqrt(
        U**2 + V**2
    )

    plt.figure(figsize=(8, 8))

    quiver = plt.quiver(
        X,
        Y,
        U,
        V,
        magnitud,
        cmap="viridis"
    )

    plt.colorbar(
        quiver,
        label="Magnitud del campo"
    )

    t = np.linspace(
        0,
        2*np.pi,
        500
    )

    xc = 2*np.cos(t)
    yc = 2*np.sin(t)

    plt.plot(
        xc,
        yc,
        color="red",
        linewidth=3,
        label=r"$x^2+y^2=4$"
    )

    plt.arrow(
        2,
        0,
        -0.4,
        0.4,
        head_width=0.15,
        color="red"
    )

    plt.title(
        "Teorema de Green\nCampo F=(x²-y³, x³+y²)"
    )

    plt.xlabel("x")
    plt.ylabel("y")

    plt.axis("equal")
    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    ruta = "output/fig_green.png"

    plt.savefig(
        ruta,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"[OK] {ruta}")


# ============================================================
# FIGURA 2 - CAMPO CONSERVATIVO
# ============================================================

def figura_potencial():

    x = np.linspace(-2, 2, 100)
    y = np.linspace(-2, 2, 100)

    X, Y = np.meshgrid(x, y)

    phi = X**2 * Y

    grad_x = 2 * X * Y
    grad_y = X**2

    plt.figure(figsize=(8, 6))

    cont = plt.contourf(
        X,
        Y,
        phi,
        levels=25,
        cmap="plasma"
    )

    plt.colorbar(
        cont,
        label="Valor del potencial"
    )

    plt.contour(
        X,
        Y,
        phi,
        levels=25,
        colors="black",
        linewidths=0.4
    )

    plt.quiver(
        X[::5, ::5],
        Y[::5, ::5],
        grad_x[::5, ::5],
        grad_y[::5, ::5]
    )

    plt.scatter(
        [0],
        [0],
        s=150,
        marker="*",
        label="A(0,0)"
    )

    plt.scatter(
        [1],
        [2],
        s=150,
        marker="*",
        label="B(1,2)"
    )

    plt.title(
        "Función Potencial φ(x,y)=x²y"
    )

    plt.xlabel("x")
    plt.ylabel("y")

    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    ruta = "output/fig_potencial.png"

    plt.savefig(
        ruta,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"[OK] {ruta}")


# ============================================================
# FIGURA 3 - STOKES
# ============================================================

def figura_stokes():

    fig = plt.figure(
        figsize=(8, 6)
    )

    ax = fig.add_subplot(
        111,
        projection="3d"
    )

    r = np.linspace(
        0,
        2,
        50
    )

    theta = np.linspace(
        0,
        2*np.pi,
        100
    )

    R, T = np.meshgrid(
        r,
        theta
    )

    X = R*np.cos(T)
    Y = R*np.sin(T)
    Z = np.zeros_like(X)

    ax.plot_surface(
        X,
        Y,
        Z,
        alpha=0.4
    )

    t = np.linspace(
        0,
        2*np.pi,
        500
    )

    xc = 2*np.cos(t)
    yc = 2*np.sin(t)
    zc = np.zeros_like(t)

    ax.plot(
        xc,
        yc,
        zc,
        color="red",
        linewidth=3,
        label="Curva C"
    )

    # Rotor(F) = (1,1,1)

    ax.quiver(
        0,
        0,
        0,
        1,
        1,
        1,
        length=1.2,
        normalize=True
    )

    ax.text(
        1,
        1,
        1,
        "rot(F)"
    )

    ax.set_title(
        "Teorema de Stokes"
    )

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")

    ax.legend()

    plt.tight_layout()

    ruta = "output/fig_stokes.png"

    plt.savefig(
        ruta,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"[OK] {ruta}")


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 60)
    print("GENERANDO VISUALIZACIONES")
    print("=" * 60)

    figura_green()

    figura_potencial()

    figura_stokes()

    print("\n[OK] Todas las figuras fueron generadas.")


if __name__ == "__main__":
    main()
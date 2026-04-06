import os
import sys
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import csv
from scipy.io import loadmat
from loader import load_mat_data
from modify import modify
from clean import clear_folder

# ── platform detection ────────────────────────────────────────────────────────
import platform

def _is_rpi() -> bool:
    try:
        return any(brand in platform.machine().lower()
                   for brand in ['arm', 'aarch64', 'raspberry'])
    except Exception:
        return False

_IS_RPI = _is_rpi()

_IS_HEADLESS = (
    os.environ.get('DISPLAY', '') == '' and
    os.environ.get('TERM', '') == '' and
    platform.system() != 'Windows' and
    not _IS_RPI
)

_BACKEND = 'Agg'

if _IS_RPI or _IS_HEADLESS:
    matplotlib.use(_BACKEND)
    _RPI_OR_HEADLESS = True
else:
    _RPI_OR_HEADLESS = False

# ── paths ──────────────────────────────────────────────────────────────────────
# Auto-detect project root: works on any machine, any user folder
# Assumes this file lives in a subfolder (e.g. "code") whose parent is the project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOUND_FILE   = os.path.join(PROJECT_ROOT, 'sound', 'ex_eusipco_2010.mat')
FIGURE_DIR   = os.path.join(PROJECT_ROOT, 'figure')
CSV_DIR      = os.path.join(PROJECT_ROOT, 'csv')

os.makedirs(FIGURE_DIR, exist_ok=True)
os.makedirs(CSV_DIR,     exist_ok=True)

# ── load signal data once ─────────────────────────────────────────────────────
x, d, miu, ord_, p, dlt, a, h1, N = load_mat_data(SOUND_FILE)
t = np.linspace(0, N / 8000, N)
ALGO_NAMES = ['APA', 'NLMS', 'IPNLMS', 'IPAPA']
COLORS     = ['purple', 'red', 'black', 'blue']


# ── plotting helpers ──────────────────────────────────────────────────────────
def setup_axes(ax):
    ax.spines['left'].set_position(('data', 0))
    ax.spines['bottom'].set_position(('data', -25))
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')
    ax.xaxis.set_ticks_position('bottom')
    ax.yaxis.set_ticks_position('left')
    ax.set_xlim(left=0)
    ax.set_ylim(bottom=-25)
    ax.set_xticks(np.arange(0, max(t) + 0.1, step=0.1))


def save_and_show(fig, path):
    fig.savefig(path)
    plt.pause(0.001)
    plt.ion()


def run_and_plot(idx):
    clear_folder(FIGURE_DIR)
    clear_folder(CSV_DIR)

    my_list = []
    avg_results = {}

    for algo_id in range(1, idx + 1):
        name = ALGO_NAMES[algo_id - 1]
        m, _ = modify(x, d, miu, ord_, p, dlt, a, h1, algo_id)
        my_list.append((name, m))

        fig, ax = plt.subplots()
        ax.plot(t, m, color=COLORS[algo_id - 1], linewidth=0.5, label=name)
        ax.set_xlabel('Time (seconds)', fontsize=10, fontweight='bold')
        ax.set_ylabel('Misalignment (dB)', fontsize=10, fontweight='bold')
        ax.legend(loc='upper right')
        setup_axes(ax)
        fig.savefig(os.path.join(FIGURE_DIR, f'{name}.png'))

        if _RPI_OR_HEADLESS:
            plt.close(fig)
            print(f"  [{name}] Figure saved to {os.path.join(FIGURE_DIR, f'{name}.png')}")
        elif idx == 1:
            plt.ion()
            plt.show()
            input(f"  [{name}] Press Enter to return to menu...")
            plt.close('all')
        else:
            plt.ion()
            plt.show()

        csv_path = os.path.join(CSV_DIR, f'misalignment_{name}.csv')
        with open(csv_path, 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['Time', 'Misalignment'])
            for ti, mi in zip(t, m):
                w.writerow([ti, mi[0]])

        mask = (t >= 0.2) & (t <= 1.0)
        avg = np.mean([m[i, 0] for i in range(len(t)) if mask[i]])
        avg_results[name] = avg

    if len(my_list) > 1:
        fig, ax = plt.subplots()
        for name, m in my_list:
            ax.plot(t, m, color=COLORS[ALGO_NAMES.index(name)], linewidth=0.3, label=name)
        ax.set_xlabel('Time (seconds)', fontsize=10, fontweight='bold')
        ax.set_ylabel('Misalignment (dB)', fontsize=10, fontweight='bold')
        handles = [plt.Line2D([0], [0], color=COLORS[ALGO_NAMES.index(n)], linewidth=0.3) for n, _ in my_list]
        ax.legend(handles, [n for n, _ in my_list], loc='upper right')
        setup_axes(ax)
        fig.savefig(os.path.join(FIGURE_DIR, 'combined.png'))

        if not _RPI_OR_HEADLESS:
            plt.ion()
            plt.show()
        else:
            plt.close(fig)
            print(f"  [Combined] Figure saved to {os.path.join(FIGURE_DIR, 'combined.png')}")

    print("\n--- Average Misalignment [0.2s - 1.0s] ---")
    for name, val in avg_results.items():
        print(f"  {name:<8}: {val:.4f} dB")

    if idx > 1 and not _RPI_OR_HEADLESS:
        input("  Press Enter to return to menu (figures will stay open)...")

    if not _RPI_OR_HEADLESS:
        plt.close('all')
    return avg_results


def show_saved():
    available = []
    for name in ALGO_NAMES:
        path = os.path.join(FIGURE_DIR, f'{name}.png')
        if os.path.exists(path):
            available.append((name, path))

    combined_path = os.path.join(FIGURE_DIR, 'combined.png')
    has_combined = os.path.exists(combined_path)

    if not available and not has_combined:
        print("No figure found. Run an algorithm first.")
        return

    print("\n--- Available figures ---")
    for i, (name, _) in enumerate(available, 1):
        print(f"  {i}. {name}")
    if has_combined:
        print(f"  {len(available) + 1}. Combined (all)")
    print(f"  q. Back to main menu")
    print()

    while True:
        choice = input("Show: ").strip().lower()
        if choice == 'q':
            break
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(available):
                name, path = available[idx]
            elif idx == len(available) and has_combined:
                name, path = 'Combined', combined_path
            else:
                print("Invalid selection.")
                continue
            img = plt.imread(path)
            fig, ax = plt.subplots()
            ax.imshow(img)
            ax.axis('off')
            if _RPI_OR_HEADLESS:
                plt.close(fig)
            else:
                fig.suptitle(name, fontsize=14, fontweight='bold')
                plt.ion()
                plt.show()
        else:
            print("Invalid selection.")


def main():
    if not _RPI_OR_HEADLESS:
        plt.ion()

    print("""
=================================================================
            AFC Simulation System  (IPAPSA)
=================================================================
  This system compares 4 adaptive filtering algorithms:
    APA    - Affine Projection Algorithm
    NLMS   - Normalized Least Mean Square
    IPNLMS - Improved Proportionate NLMS
    IPAPA  - Improved Proportionate APA

  Each run clears previous results.
=================================================================
""")

    while True:
        print("""Main Menu:
  1. APA     - Run Affine Projection Algorithm
  2. NLMS    - Run Normalized LMS
  3. IPNLMS  - Run Improved Proportionate NLMS
  4. IPAPA   - Run Improved Proportionate APA
  5. ALL     - Run all 4 algorithms and compare

  s. Show    - View saved figures
  c. Clear   - Clear all saved figures and data
  q. Quit
""")
        choice = input("Your choice: ").strip().lower()

        if choice in ['1', '2', '3', '4']:
            run_and_plot(int(choice))
        elif choice == '5':
            run_and_plot(4)
        elif choice == 's':
            show_saved()
        elif choice == 'c':
            clear_folder(FIGURE_DIR)
            clear_folder(CSV_DIR)
            print("Cleared figure and data folders.")
        elif choice == 'q':
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Try 1-5, s, c, or q.")


if __name__ == '__main__':
    main()

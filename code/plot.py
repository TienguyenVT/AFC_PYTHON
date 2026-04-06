import numpy as np
import matplotlib.pyplot as plt
import os

dir = r'C:\Documents\NCKH\IPAPSA for AFC using prefilter in HAs\Simulink\Code\De_tai_sinh_vien_2024-main\code_chuan\figure'

my_list = []

def reset_variables():
    global my_list
    my_list = []

def plot_one_misalignment(t, m, select):
    fig, ax = plt.subplots()
    colors = ['purple', 'red', 'black', 'blue']
    labels = ['APA', 'NLMS', 'IPNLMS', 'IPAPA']

    ax.plot(t, m, color=colors[select-1], linewidth=0.5, label=labels[select-1])
    ax.set_xlabel('Time (seconds)', fontsize=10, fontweight='bold')
    ax.set_ylabel('Misalignment', fontsize=10, fontweight='bold')
    ax.legend(loc='upper right')

    ax.spines['left'].set_position(('data', 0))
    ax.spines['bottom'].set_position(('data', -25))
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')
    ax.xaxis.set_ticks_position('bottom')
    ax.yaxis.set_ticks_position('left')

    ax.set_xlim(left=0)
    ax.set_ylim(bottom=-25)
    ax.set_xticks(np.arange(0, max(t) + 0.1, step=0.1))

    plt.savefig(os.path.join(dir, f'{labels[select-1]}.png'))
    plt.close(fig)


#select 1 : APA  / purple
#select 2 : NLMS / red
#select 3 : IPNLMS / black
#select 4 : IPAPA / blue

def plot_misalignment(t, m_list):
    fig, ax = plt.subplots()
    base_colors = ['purple', 'red', 'black', 'blue']
    base_labels = ['APA', 'NLMS', 'IPNLMS', 'IPAPA']

    colors = (base_colors * (len(m_list) // len(base_colors) + 1))[:len(m_list)]
    labels = (base_labels * (len(m_list) // len(base_labels) + 1))[:len(m_list)]

    for i, m in enumerate(m_list):
        ax.plot(t, m, color=colors[i], linewidth=0.3)

    ax.set_xlabel('Time (seconds)', fontsize=10, fontweight='bold')
    ax.set_ylabel('Misalignment', fontsize=10, fontweight='bold')

    ax.spines['left'].set_position(('data', 0))
    ax.spines['bottom'].set_position(('data', -25))
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')
    ax.xaxis.set_ticks_position('bottom')
    ax.yaxis.set_ticks_position('left')

    ax.set_xlim(left=0)
    ax.set_ylim(bottom=-25)
    ax.set_xticks(np.arange(0, max(t) + 0.1, step=0.1))

    labels = (base_labels * (len(m_list) // len(base_labels) + 1))[:len(m_list)]
    handles = [plt.Line2D([0], [0], color=color, linewidth=0.3) for color in colors]
    sorted_labels = ['NLMS', 'APA'] + [label for label in labels if label not in ['NLMS', 'APA']]
    sorted_handles = [handles[labels.index(label)] for label in sorted_labels]
    ax.legend(sorted_handles, sorted_labels, loc='upper right')

    plt.savefig(os.path.join(dir, 'combined_plot.png'))

def show_figure(file_path):
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return
    def on_key(event):
        if event.key == 'q':
            plt.close(event.canvas.figure)

    img = plt.imread(file_path)
    fig, ax = plt.subplots()
    ax.imshow(img)
    ax.axis('off')
    fig.canvas.mpl_connect('key_press_event', on_key)
    plt.ion()
    plt.show()
import numpy as np

def FW(graph, doPrint = True):
    for k in range(len(graph)):
        if doPrint: print(f"K: {k}", *graph,"------------",sep="\n")
        for i in range(len(graph)):
            for j in range(len(graph)):
                s = graph[i][k] + graph [k][j]
                if graph[i][j] > s:
                    graph[i][j] = s
    if doPrint: print(f"K: {k + 1}", *graph,"------------",sep="\n")
    return [row[:] for row in graph]


if __name__ == "__main__":
    wiki_example_base = [
        [0,        np.inf,   -2,      np.inf],
        [4,        0,        3,       np.inf],
        [np.inf,   np.inf,   0,       2     ],
        [np.inf,   -1,       np.inf,  0     ]
    ]

    wiki_example_negative_loop_0 = [
        [0,        np.inf,   -2,      np.inf],
        [4,        0,        3,       -2    ],
        [np.inf,   np.inf,   0,       2     ],
        [np.inf,   -1,       np.inf,  0     ]
    ]

    wiki_example_negative_loop_1 = [
        [0,        np.inf,   -2,      np.inf],
        [4,        0,        3,       np.inf],
        [np.inf,   np.inf,   0,       -3    ],
        [np.inf,   -1,       np.inf,  0     ]
    ]

    # FW(wiki_example_base)
    FW(wiki_example_negative_loop_1)

# https://en.wikipedia.org/wiki/Floyd%E2%80%93Warshall_algorithm

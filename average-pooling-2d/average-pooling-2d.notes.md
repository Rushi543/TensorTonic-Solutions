X originally is [h,w]

we need to break it into patches each so 

w -&gt; w_out * p

so one row with w columns turns into w_out patches of p columns 

```
h = h_out * p
w = w_out * p

(h, w) → (h_out, p, w_out, p)
```

X = np.array([

    [ 1,  2,  3,  4,  5,  6,  7],

    [ 8,  9, 10, 11, 12, 13, 14],

    [15, 16, 17, 18, 19, 20, 21],

    [22, 23, 24, 25, 26, 27, 28],

    [29, 30, 31, 32, 33, 34, 35]

])



h_out = 5 // 2  # 2

w_out = 7 // 2  # 3

X = X[:4, :6]

[[ 1,  2,  3,  4,  5,  6],

 [ 8,  9, 10, 11, 12, 13],

 [15, 16, 17, 18, 19, 20],

 [22, 23, 24, 25, 26, 27]]



X = X.reshape(2, 2, 3, 2)



[

    [

        [[1, 2], [3, 4], [5, 6]],

        [[8, 9], [10,11], [12,13]]

    ],

    [

        [[15,16], [17,18], [19,20]],

        [[22,23], [24,25], [26,27]]

    ]

]



| Axis | Size | Meaning |

|---|---:|---|

| 0 | 2 | Number of patch rows |

| 1 | 2 | Height of each patch |

| 2 | 3 | Number of patch columns |

| 3 | 2 | Width of each patch |

------
To access top left patch
X[0, :, 0, :]

# [[1, 2],

#  [8, 9]]



---

---

---

Since patches are on axes 1 and 3 we take average across those to remove those axes 

> Axes 1 and 3 represent the rows and columns **within each patch**. Averaging over these axes reduces each patch to a single value, preserving axes 0 and 2, which represent the patch positions.

X.mean(axis=(1, 3))
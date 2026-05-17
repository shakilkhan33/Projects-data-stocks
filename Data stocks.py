
import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import statistics
from sklearn.metrics import accuracy_score

df_train = yf.Ticker('AMZN').history(start = '2020-1-1', end = '2020-1-31')
df_train.head().round(2)
df_train = df_train.iloc[:,:-3]
df_train.head().round(2)
df_train.reset_index(inplace= True)
df_train.head().round(2)
df_train["Date"] = [i.date() for i in df_train.Date]
df_train.head().round(2)
# future close change
df_train['fcc'] = [np.sign(df_train.Close.loc[i+1] - df_train.Close.loc[i]) for i in range(len(df_train)-1)] + [np.nan]
print(df_train.head().round(2))
#visualization
def cs_visualize(hp, op, cp, lp, x=0, details=False, linewidth=20):
    if cp > op:
        color = 'green'
    elif cp < op:
        color = 'red'
    else:
        color = 'black'

    plt.plot([x, x], [lp, hp], c=color)

    if cp != op:
        plt.plot([x, x], [op, cp], c=color, linewidth=linewidth)
    else:
        plt.plot([x - 0.1, x + 0.1], [op, cp], c=color, linewidth=1)

    if details:
        plt.text(x + 0.01, hp, 'high')
        plt.text(x + 0.01, lp, 'low')
        plt.text(x + 0.01, cp, 'close')
        plt.text(x + 0.01, op, 'open')
plt.figure(figsize=(2,4))
cs_visualize(hp=10, op=3, cp=7, lp=1, details=False, linewidth=20)
plt.figure(figsize=(2,4))
cs_visualize(hp=10, op=3, cp=7, lp=1, details=False, linewidth=20)
plt.figure(figsize=(2,4))
cs_visualize(hp=10, op=7, cp=3, lp=1, details=True, linewidth=20)
plt.figure(figsize=(2,4))
cs_visualize(hp=10, op=5, cp=5, lp=1)
plt.figure(figsize=(2,4))
cs_visualize(hp=5, op=5, cp=5, lp=5)
# plt.show()

def cs_visualize_df(data, M=0 , N=None):
    plt.figure(figsize=(20,5))
    for i in data.index[M:N]:
        hp,op,cp,lp = data[['High','Open','Close', 'Low']].loc[i]
        cs_visualize(hp,op,cp,lp,x=i)

cs_visualize_df(df_train, M=0, N=None)


def encoder(hp, op, cp, lp):
    if hp > op > cp > lp: return 'a'
    if hp == op > cp > lp: return 'b'
    if hp == op > cp == lp: return 'c'
    if hp > op > cp == lp: return 'd'

    if hp > cp > op > lp: return 'e'
    if hp == cp > op > lp: return 'f'
    if hp == cp > op == lp: return 'g'
    if hp > cp > op == lp: return 'h'

    if hp > op == cp > lp: return 'i'
    if hp == op == cp > lp: return 'j'
    if hp == op == cp == lp: return 'k'
    if hp > op == cp == lp: return 'l'

encoder(hp=10, op=10, cp=7, lp=1)
#Encoding
def df_encoder(data):
    data_ = data.copy()
    encoder_list = []
    for i in data_.index:
        hp, op, cp, lp = data_[['High','Open', 'Close', 'Low']].loc[i]
        encoder_list.append(encoder(hp, op, cp, lp))
    data_['code'] = encoder_list
    return data_
df_train = df_encoder(df_train)
df_train.head().round(2)
cs_visualize_df(df_train, M=0, N=None)
plt.xticks(range(len(df_train)), df_train.code)
plt.grid(axis='x');
print(plt.show())
def change_points(data):
    data_ = data.copy()
    change_pts, change_types = [True], ['Start']

    for i in range(1, len(data_) - 1):

        left_change = int(np.sign(data_['Close'][i] - data_['Close'][i - 1]))
        right_change = int(np.sign(data_['Close'][i + 1] - data_['Close'][i]))

        if left_change != right_change:
            change_pts.append(True)
        else:
            change_pts.append(False)

        change_types.append((left_change, right_change))

    change_pts.append(False)
    change_types.append('End')

    data_['change_points'] = change_pts
    data_['change_types'] = change_types

    return data_
df_train = change_points(df_train)
df_train.head().round(2)
df_train = change_points(df_train)
df_train.tail().round(2)

def cp_visualizer(data, M=0, N=None):
    plt.figure(figsize=(20,5))
    plt.plot(data.index[M:N], data.Close[M:N], alpha=0.2)
    color_list = ['black', 'red']
    plt.scatter(data.index[M:N], data.Close[M:N], c=[color_list[i] for i in data.change_points[M:N]])
    plt.xticks(data.index[M:N], data.code[M:N], fontsize=12)
    plt.grid();

cp_visualizer(df_train, M=0, N=None)
def segmentation(data):
    segment_list, trend_list = [], []
    pattern = ''

    for i in range(len(data) - 1):
        pattern += data.code[i]

        if data.change_points.loc[i]:
            segment_list.append(pattern)
            j = i
            while True:
                if data.change_types[j + 1][0] != 0:  # first non-equal direction
                    trend_list.append(data.change_types[j + 1][0])
                    break
                j += 1

            pattern = ''

    df_seg = pd.DataFrame()
    df_seg['kts'] = segment_list
    df_seg['trend'] = trend_list

    df_seg_unique = pd.DataFrame(df_seg.value_counts()).reset_index()

    return df_seg_unique

PSet = segmentation(df_train)
PSet.head()

def whethersub(X, Y):
    if len(X) > len(Y): return 0
    else:
        k = 0
        for i in range(len(X)):
            if X[i] in Y[k:]:
                k = Y.find(X[i], k)+1
            else:
                return 0
    return 1

whethersub('ab', 'dabc')
whethersub('ab', 'dabc')
whethersub('ab', 'dbac')
whethersub('ab', 'dbeac')
whethersub('aec', 'abcde')
whethersub('aec', 'abcde')
whethersub('cd', 'abcde')

def onum(pset):
    pset_ = pset.copy()
    onum_list = []
    for i in range(len(pset)):
        total = 0
        for j in range(len(pset)):
            total += whethersub(pset_.loc[i, 'kts'], pset_.loc[j, 'kts'])* pset_.loc[j, 'count']
        onum_list.append(total)
    pset_['onum'] = onum_list
    return pset_

PRSet = onum(PSet)
print(PRSet.head())


def sametrendnum(pset):
    pset_ = pset.copy()
    sametrendnum_list = []
    for i in range(len(pset_)):
        total = 0
        for j in range(len(pset_)):
            if whethersub(pset_.loc[i,'kts'], pset_.loc[j,'kts']) & (pset_.loc[i,'trend'] == pset_.loc[j, 'trend']):
                total += pset_.loc[j, 'count']
        sametrendnum_list.append(total)
    pset_['sametrendnum'] = sametrendnum_list
    return pset_


PRSet = sametrendnum(PRSet)
print(PRSet.head())

def pacc(pset):
    pset_ = pset.copy()
    pset_['pacc'] = pset_['sametrendnum'] / pset_['onum']
    return pset_
PRSet = pacc(PRSet)
PRSet.head().round(2)

def subsequence_model_predict(kts, prset):
    best_pattern = []
    best_pacc = [0]
    best_trend = []
    for i in range(len(prset)):
        if (whethersub(prset.loc[i, 'kts'], kts)):
            if prset.loc[i , 'pacc'] > best_pacc[-1]:
                best_pattern = [prset.loc[i, 'kts']]
                best_pacc = [prset.loc[i, 'pacc']]
                best_trend = [prset.loc[i, 'trend']]
            elif prset.loc[i , 'pacc'] == best_pacc[-1]:
                best_pattern.append(prset.loc[i, 'kts'])
                best_pacc.append(prset.loc[i, 'pacc'])
                best_trend.append(prset.loc[i, 'trend'])

    if len(best_trend) == 0:
        pred = statistics.mode(prset.trend)
    elif len(best_trend) == 1:
        pred = best_trend[0]
    else:
        pred = statistics.mode(best_trend)

    return{'Best Pattern':best_pattern, 'Best PACC': best_pacc, 'Best Trend': best_trend, 'Prediction':pred}


subsequence_model_predict('aaee', PRSet)
subsequence_model_predict('acd', PRSet)

df_test = yf.Ticker('AMZN').history(start = '2020-2-1', end = '2020-2-28')
df_test.reset_index(inplace=True)
df_test = df_test.iloc[:,:-3]
df_test['Date'] = [i.date() for i in df_test.Date]
df_test = df_encoder(df_test)
df_test['fcc'] = [np.sign(df_test.Close.loc[i+1]-df_test.Close.loc[i]) for i in range(len(df_test)-1)]+[np.nan]
print(df_test.head().round(2))


def test_data_prep(data, N=5):
    test_data = []
    for i in range(len(data) - N):
        kts = ''
        for j in range(N):
            kts += data.code.loc[i + j]
        test_data.append((kts, data.fcc.loc[i + j]))

    if type(test_data[-1][-1]) != float:
        test_data.pop()

    return test_data
test_data = test_data_prep(df_test)
print(test_data)
# Prediction

def subsequence_model_score(data, prset):
    pred_trend_test = [subsequence_model_predict(kts, prset)['Prediction'] for (kts,trend) in data]
    actual_trend_test = [trend for (kts,trend) in data]
    return accuracy_score(pred_trend_test,  actual_trend_test)

subsequence_model_score(test_data, PRSet)














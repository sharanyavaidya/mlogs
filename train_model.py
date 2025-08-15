import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib
data = {
    'math': [75, 65, 78, 45, 30, 60, 80, 40, 20, 50],
    'science': [20, 68, 45, 82, 63, 81, 20, 40, 60, 70],
    'english': [30, 70, 45, 65, 98, 42, 30, 30, 60, 55],
    'result': ['fail', 'pass', 'pass', 'pass', 'fail', 'fail', 'pass', 'fail', 'fail', 'pass']
}


df = pd.DataFrame(data)
df['result'] = df['result'].map({'pass': 1, 'fail': 0})

x = df[['math', 'science', 'english']]
y = df['result']


x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2)
#call the model
model = LogisticRegression()
model.fit(x_train, y_train)
joblib.dump(model,'model.pkl')


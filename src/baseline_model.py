from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
import environment
from get_preprocessor import get_preprocessor

baseline_model = LogisticRegression(max_iter=1000, random_state=environment.Random_State)
"""When should a support assistant decline to answer an unfamiliar question?"""
from sklearn.feature_extraction.text import TfidfVectorizer

# Policy number, searchable phrases and approved answer.
POLICIES = [
    ('return window return item days', 'Return unused goods within 14 days.'),
    ('change address delivery location', 'Edit the address before dispatch.'),
    ('lost missing parcel package', 'Report a missing parcel through Orders.'),
    ('refund payment bank processing', 'Allow five business days after approval.'),
    ('cancel subscription membership', 'Open Membership and choose Cancel.'),
    ('damaged broken item replacement', 'Request a replacement with a photo.'),
    ('invoice tax receipt download', 'Download the invoice from Order details.'),
    ('track shipment tracking status', 'Use the tracking link on your order.')]
QUESTIONS = [
    ('return item', 'how many days for returns'), ('change my address', 'edit delivery location'),
    ('parcel is missing', 'lost package'), ('bank refund', 'refund processing time'),
    ('cancel my membership', 'stop subscription'), ('broken item', 'replace damaged goods'),
    ('tax receipt', 'download invoice'), ('track shipment', 'tracking status')]
UNKNOWN = ['change my name', 'cancel flight', 'tax rate', 'report a lost card',
           'weather', 'bank address', 'membership price', 'reward points']


class Assistant:
    def __init__(self):
        self.encoder = TfidfVectorizer(analyzer='char_wb', ngram_range=(3, 5))
        self.index = self.encoder.fit_transform([p[0] for p in POLICIES])

    def ask(self, query, threshold):
        scores = (self.index @ self.encoder.transform([query]).T).toarray().ravel()
        i = int(scores.argmax())
        if scores[i] <= 0 or scores[i] < threshold:
            return None, 'Escalate to support'
        return i, POLICIES[i][1]


def run(levels):
    bot = Assistant()
    cases = [(q, i) for i, pair in enumerate(QUESTIONS) for q in pair]
    cases.extend((q, None) for q in UNKNOWN)
    for cutoff in levels:
        correct = wrong = skipped = 0
        for query, label in cases:
            answer, _ = bot.ask(query, cutoff/100)
            if answer is None:
                skipped += 1
            elif answer == label:
                correct += 1
            else:
                wrong += 1
        assert correct + wrong + skipped == 24
        yield correct, wrong, skipped

"""Reproducibilan eksperiment s UCI SMS Spam Collection skupom."""
import hashlib
import json
import math
import platform
import random
import statistics
import sys
import zipfile
from pathlib import Path
from bloom_filter import BloomFilter

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / 'data' / 'sms_spam_collection.zip'
EXPECTED_SHA256 = '1587ea43e58e82b14ff1f5425c88e17f8496bfcdb67a583dbff9eefaf9963ce3'
SEED = 42

def main():
    raw = ARCHIVE.read_bytes()
    checksum = hashlib.sha256(raw).hexdigest()
    if checksum != EXPECTED_SHA256:
        raise ValueError('Kontrolna suma arhive se ne podudara.')
    with zipfile.ZipFile(ARCHIVE) as z:
        lines = z.read('SMSSpamCollection').decode('utf-8').splitlines()
    rows = [line.split('\t', 1) for line in lines if '\t' in line]
    messages = sorted({message for label, message in rows if message})
    random.Random(SEED).shuffle(messages)
    n = int(len(messages)*0.7)
    inserted, queries = messages[:n], messages[n:]
    assert not set(inserted).intersection(queries)
    result = {'dataset':'UCI SMS Spam Collection', 'dataset_sha256': checksum,
              'rows':len(rows),'unique_messages':len(messages),'duplicates_removed':len(rows)-len(messages),
              'seed':SEED,'inserted_count':len(inserted),'negative_queries':len(queries),
              'min_utf8_bytes':min(len(x.encode('utf-8')) for x in messages),
              'max_utf8_bytes':max(len(x.encode('utf-8')) for x in messages),
              'median_utf8_bytes':statistics.median(len(x.encode('utf-8')) for x in messages),
              'python':sys.version,'platform':platform.platform(),'results':[]}
    for bits_per_item in (4, 8, 12):
        m=bits_per_item*n
        k=max(1,round(bits_per_item*math.log(2)))
        bloom=BloomFilter(m,k)
        for value in inserted: bloom.add(value)
        false_negatives=sum(not bloom.might_contain(v) for v in inserted)
        false_positives=sum(bloom.might_contain(v) for v in queries)
        expected=(1-math.exp(-k*n/m))**k
        result['results'].append({'bits_per_element':bits_per_item,'m_bits':m,'k':k,
            'bit_array_bytes':len(bloom._bits),'false_negatives':false_negatives,
            'false_positives':false_positives,'negative_queries':len(queries),
            'false_positive_rate':false_positives/len(queries),'theoretical_approx':expected})
    out=ROOT/'results'
    out.mkdir(exist_ok=True)
    (out/'sms_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__': main()

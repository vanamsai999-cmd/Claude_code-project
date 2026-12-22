import pandas as pd, numpy as np
shop = pd.DataFrame({
 "order_id": [101,102,103,104,105,106,107,108,109,110,111,112,110],
 "customer": [" asha","Ben","CHLOE","Asha ","Dev","ben","Eve","Dev","Chloe","Farah","Eve","Gita","Farah"],
 "city": ["Leeds","London","London","Leeds",None,"London","Manchester","Leeds","London","Manchester","Manchester","Leeds","Manchester"],
 "date": ["2026-01-05","2026-01-07","2026-01-07","2026-02-11","2026-02-14","2026-02-20","2026-03-02","2026-03-03","2026-03-15","2026-03-21","2026-03-28","2026-03-30","2026-03-21"],
 "category": ["Books","Tech","Tech","Home","Books","Tech","Home","Tech","Books","Home","Tech","Books","Home"],
 "qty": [2,1,1,3,1,2,1,1,4,2,1,np.nan,2],
 "price": ["12.50","899","1,250","20","15","45","60","1,100","8.75","35","999","10","35"],
 "rating": [5,4,np.nan,3,4,5,2,4,5,np.nan,3,4,np.nan],
})

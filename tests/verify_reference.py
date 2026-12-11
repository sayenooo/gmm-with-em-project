"""Compare generated results with the rounded reference table, not an exact byte hash."""
import numpy as np
from pathlib import Path
import json
p=Path("results/model_selection.csv")
a=np.loadtxt(p,delimiter=",",skiprows=1)
assert a.shape==(4,9) and np.isfinite(a).all()
np.testing.assert_array_equal(a[:,0],[2,3,4,5])
np.testing.assert_array_equal(a[:,6],[12,12,12,12])
reference=np.array([[-5091.70,10205.39,10259.38],[-4955.68,9945.35,10028.79],[-4944.99,9935.99,10048.87],[-4937.71,9933.41,10075.74]])
np.testing.assert_allclose(a[:,1:4],reference,atol=.02,rtol=0)
assert int(a[np.argmin(a[:,2]),0])==5
assert int(a[np.argmin(a[:,3]),0])==3
assert "Strict convergence: True" in Path("results/summary.txt").read_text()
report={"scope":"Reference replay on course CSV, not external validation","numpy":np.__version__,"converged_starts":int(a[:,6].sum()),"best_aic_k":5,"best_bic_k":3,"max_absolute_reference_difference":float(np.max(np.abs(a[:,1:4]-reference)))}
Path("results/ci-replay.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report))

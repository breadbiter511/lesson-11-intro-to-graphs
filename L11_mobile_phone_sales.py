import matplotlib.pyplot as plt
import numpy as np
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
sales = [1296,931,652,512,322,381,309,288,242,351,1476,1311]
plt.figure(figsize=(24,10))
plt.title("Phone_sales_2024")
plt.plot(months,sales,color='green', marker='o', linestyle='dashed',linewidth=2, markersize=12)
plt.xlabel("MONTHS")
plt.ylabel("SALES")
plt.legend()
plt.show()
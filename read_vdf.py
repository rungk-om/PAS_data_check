from spacepy import pycdf

inputfile = "data/solo_L2_swa-pas-vdf_20260118_V02.cdf"

cdf = pycdf.CDF(inputfile)
print(cdf)

cdf.close()
exit()
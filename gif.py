import imageio.v3 as iio
filenames = ['amrithakv/1.png', 'amrithakv/2.png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('/Users/amrithakv/gif.gif', images, duration = 10000, loop = 0)
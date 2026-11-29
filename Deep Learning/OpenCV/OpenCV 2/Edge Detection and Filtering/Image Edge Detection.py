from diyanLib.imports.cv import *
from diyanLib.utils import progress_bar

def show(image:cv2.typing.MatLike,title:str='Result'):
    plt.figure(figsize=(8,8))

    if len(image.shape) == 2:
        plt.imshow(image,cmap='gray')
    else:
        plt.imshow(to_rgb(image))

    plt.title(title)
    plt.axis('off')
    plt.show()

def ed(img_path):
    image = cv2.imread(img_path)

    if image is None:
        print('[ERR] Image not found.')
        return

    gray_image = cv2.cvtColor(image,b2g)
    show(gray_image,"Org Gray Img")

    print("Select an option:")
    options = ['Sobel Edge Detection','Canny Edge Detection','Laplacian Edge Detection','Gaussian Smoothing','Median Filtering','Exit' ]

    val = 1
    for i in options:
        print(f'\t{val}. {i}')
        val+=1

    while True:
        choice = input('Enter your choice (1-6 or name): ').strip().lower()

        if choice=='1' or choice.startswith('s'):
            sobel_x = cv2.Sobel(gray_image,cv2.CV_64F,1,0,ksize=3)
            sobel_y = cv2.Sobel(gray_image,cv2.CV_64F,0,1,ksize=3)
            combined_sobel = cv2.bitwise_or(sobel_x.astype(np.uint8),sobel_y.astype(np.uint8))
            show(combined_sobel,'Sobel Edge Detection')

        elif choice=='2' or choice.startswith('c'):
            try:
                print("Adjust thresholds for Canny (default: 100 and 200)")
                lower_thres = int(input('Enter lower threshold: '))
                upper_thresh = int(input('Enter upper threshold: '))

            except ValueError:
                lower_thres = 100
                upper_thresh = 200
            edges = cv2.Canny(gray_image,lower_thres,upper_thresh)
            show(edges,'Canny Edge Detection')

        elif choice=='3' or choice.startswith('l'):
            laplacian = cv2.Laplacian(gray_image,cv2.CV_64F)
            show(np.abs(laplacian).astype(np.uint8),'Laplacian Edge Detection')

        elif choice=='4' or choice.startswith('g'):
            print('Adjust kernel size for Gaussian blur (must be odd, default: 5)')
            try:
                kernel_size = int(input('Enter kernel size (odd number): '))
                if kernel_size%2==0:
                    print('Not a odd number.')
                    raise ValueError
            except ValueError:
                kernel_size = 5

            blurred = cv2.GaussianBlur(image,(kernel_size,kernel_size),0)
            show(blurred,'Gaussian Smoothed Image')

        elif choice=='5' or choice.startswith('m'):
            print('Adjust kernel size for median filtering (must be odd, default: 5)')
            try:
                kernel_size = int(input('Enter kernel size (odd number): '))
                if kernel_size%2==0:
                    print('Not a odd number.')
                    raise ValueError
            except ValueError:
                kernel_size = 5

            median_filtered = cv2.medianBlur(image,kernel_size)
            show(median_filtered,'Median Filtered Image')

        else:
            print('Exit in progress.')
            progress_bar(delay=0.5)
            print('Successfully Exited Program.')
            break

ed('colorpic.jpg')
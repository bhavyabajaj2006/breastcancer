import SimpleITK as sitk
import os
import matplotlib.pyplot as plt


pre_path = 'patient_001/3.000000-ax dyn pre-93877'
post_path = 'patient_001/5.000000-ax dyn 1st pass-59529'

def safe_read_dicom(path):
    reader = sitk.ImageSeriesReader()
    series_ids = reader.GetGDCMSeriesIDs(path)

    file_names = reader.GetGDCMSeriesFileNames(path, series_ids[0])
    reader.SetFileNames(file_names)
    return reader.Execute()


image_pre = safe_read_dicom(pre_path)
image_post = safe_read_dicom(post_path)

if image_pre and image_post:
    print("Success! Both volumes are ready.")
    
   
    subtracted = sitk.Subtract(image_post, image_pre)
    sitk.WriteImage(subtracted, 'subtracted_volume.nii.gz')
    print("Saved subtracted volume as NIfTI.")
    nda = sitk.GetArrayFromImage(image_pre)
    plt.imshow(nda[80, :, :], cmap='gray')
    plt.title("Middle Slice of Pre-Contrast Scan")
    plt.show()
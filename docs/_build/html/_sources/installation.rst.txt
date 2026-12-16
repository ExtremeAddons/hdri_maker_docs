.. _installation:

==============================================
Installation
==============================================

**We highly recommend using Blender 4.2 or higher!**

This chapter is dedicated to the first installation of the addon. If you have already installed the addon and want to
update it, you can go to the chapter :ref:`update_only_the_addon`


------------------------------------------------------------------------------------------------------------------------

==============================================
Install the Addon
==============================================

The installation of the addon (Core) depends on where you purchased it. Choose your method below.

- Follow **Method A** if you purchased on SuperHive (Formerly BlenderMarket): :ref:`install_from_superhive`
- Follow **Method B** if you purchased on Gumroad or other sources: :ref:`manual_extension_installation_from_zip`



------------------------------------------------------------------------------------------------------------------------


.. _install_from_superhive:

Method A: SuperHive (Blender 4.2+)
***************************************************************

.. image:: _static/_images/logos/superhive_logo_wide_01.webp
   :class: rounded-img
   :width: 100%


This method is for users who purchased on SuperHive and use Blender 4.2 or later. The new repository system simplifies both installation and future updates.


.. admonition:: Installation From SuperHive
    :class: youtube

        .. raw:: html

            <a href="https://www.youtube.com/watch?v=iCOzHY0oQFg" target="_blank" rel="noopener noreferrer" title="YouTube video player" style="position:relative;display:inline-block;max-width:100%;width:560px;text-decoration:none;"><img src="_static/_images/youtube/iCOzHY0oQFg.jpg" alt="YouTube video player" style="display:block;width:100%;height:auto;border-radius:6px;"><span style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:68px;height:48px;background:rgba(205,32,31,0.9);border-radius:12px;display:flex;align-items:center;justify-content:center;"><span style="width:0;height:0;border-style:solid;border-width:10px 0 10px 18px;border-color:transparent transparent transparent #ffffff;margin-left:3px;"></span></span></a>

|


1. **Go to your SuperHive Order Page (make sure you are logged in):**
    .. raw:: html

        <a href="https://superhivemarket.com/account/orders" target="_blank" rel="noopener noreferrer">https://superhivemarket.com/account/orders</a>

2. **Drag and drop the addon from the order page directly into your Blender 4.2+ window.**

    .. image:: _static/_images/installation/superhive_drag_and_drop_01.jpg
        :align: center
        :width: 800
        :alt: SuperHive drag and drop 01

3. **Click Add Repository... when prompted (Skip if you already configured it in the past).**

    .. image:: _static/_images/installation/set_sh_repo_01.jpg
        :align: center
        :width: 800
        :alt: Set SuperHive repository in Blender 01

4. **Set Api Token (Skip if you already configured it in the past).**

    .. image:: _static/_images/installation/set_sh_api_token_in_blender_01.jpg
        :align: center
        :width: 800
        :alt: Set SuperHive API token in Blender 01


5. **Make sure to press Install from Extensions:**

    .. image:: _static/_images/installation/first_installation_extension.jpg
        :align: center
        :width: 800
        :alt: Install from SuperHive 01


6. **Ensure the addon is checked and activated in your Addons list.**

    .. image:: _static/_images/installation/check_addon_installed_01.jpg
        :align: center
        :width: 800
        :alt: Check addon installed 01


|

------------------------------------------------------------------------------------------------------------------------


.. _manual_extension_installation_from_zip:

Method B: Manual Zip (Gumroad or others)
********************************************************************

.. image:: _static/_images/logos/gumroad_logo_wide_01.webp
   :class: rounded-img
   :width: 100%


This method is dedicated to those who purchased on Gumroad or prefer a manual installation.



.. admonition:: Installation From Gumroad or other sources
    :class: youtube

        .. raw:: html

            <a href="https://www.youtube.com/watch?v=ActXR3EmUdI" target="_blank" rel="noopener noreferrer" title="YouTube video player" style="position:relative;display:inline-block;max-width:100%;width:560px;text-decoration:none;"><img src="_static/_images/youtube/ActXR3EmUdI.jpg" alt="YouTube video player" style="display:block;width:100%;height:auto;border-radius:6px;"><span style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:68px;height:48px;background:rgba(205,32,31,0.9);border-radius:12px;display:flex;align-items:center;justify-content:center;"><span style="width:0;height:0;border-style:solid;border-width:10px 0 10px 18px;border-color:transparent transparent transparent #ffffff;margin-left:3px;"></span></span></a>


|


1. **Download the addon file from your order page:** https://app.gumroad.com/library

    .. image:: _static/_images/installation/addon_zipped_01.jpg
        :align: center
        :width: 250
        :alt: Addon zipped 01

    |

.. important::
    The file must remain in **zip format**. Do not unzip it. If your browser automatically unzips the file, compress
    it again or use another browser.

2. **Open Blender and drag the zip file directly into the Blender window.**

    .. image:: _static/_images/installation/install_addon_drag_and_drop_file_zip.jpg
        :align: center
        :width: 600
        :alt: Drag and drop addon 01

3. **Search for HDRi Maker in your installed addons list and mark the checkbox to activate it.**

    .. image:: _static/_images/installation/check_addon_installed_01.jpg
        :align: center
        :width: 800
        :alt: Install addon zip in Blender 2




------------------------------------------------------------------------------------------------------------------------


.. _how_to_install_libraries:

==============================================
Install the addon library
==============================================

.. important::

    This step is not necessary if you are just updating the addon from a version of HDRi Maker 3.0.XXX to a higher version!

|

- If you have installed the addon correctly, now you can proceed with the installation of the library.

.. Note:: If you are a user coming from a version of HDRi Maker 2.0 you can convert your library **HDRI_MAKER_LIB**
          In the new library, just follow this guide: :ref:`convert_old_library` This allows you to avoid downloading the
          library 1k 2k 4k and 8k. In addition you can check later what you are missing in the library
          via the menu in the preferences under "UPDATES" (TAB) in which under you will have the full picture of what is online and what
          you have already installed.

          .. image:: _static/_images/preferences/update_libraries_menu_01.png
              :align: center
              :width: 600
              :alt: Updates tab

Step 1
******

Download the file HDRiMkr_1k_vol_1.exapack, this is the package containing the 1k resolution files,
it is also the smallest package in terms of Size, so it is easy and fast. You can download the others at any time.
**You can download all the .exapack files and run everything at once if you wish**

------------------------------------------------------------------------------------------------------------------------

Step 2
******

When you have finished downloading the **exapack** files you want to install, go to the HDRi Maker Preferences window
and go to the **Install Libraries** (TAB) section and press the "Default Library" button you see in the following image
in red.

.. Tip:: If you do not see the HDRi Maker Welcome panel, you can open it by pressing the "N" key on the keyboard.

.. image:: _static/_images/installation/go_to_install_libraries_01.png
    :align: center
    :width: 600
    :alt: Go to install libraries 01

When you press this button, a file browser will open, you will have to choose a location on your computer where the
root folder of the entire **Default Library** will be created

.. Warning:: 1. Do not choose the path in the path where blender installs the addons!
             2. Avoid choosing paths on LAN connected disks, resources may not be reachable
             3. If you are also installing the expansion.exapack, these will be installed in another root folder, in the same location where the **Default Library** is located
             4. It is not recommended to use an external Hard Disk connected via USB (Unless it is an external SSD disk)


------------------------------------------------------------------------------------------------------------------------

Step 3
******

Now the situation should look like this, where the **"Choose Exapacks"** button appears.

.. image:: _static/_images/installation/choose_exapacks_ready.png
    :align: center
    :width: 800
    :alt: Choose Exapacks ready

|

Press the **"Choose Exapacks"** button and select the **.exapack** files you just downloaded. You can choose them all,
just make sure to select them within the File Browser. **(The files not selected will be ignored)**
Then press the button in the file browser window **Choose Exapacks** to confirm



.. image:: _static/_images/installation/browse_exapack_to_install_01.png
    :align: center
    :width: 800
    :alt: Browse exapack to install 01


------------------------------------------------------------------------------------------------------------------------

Step 4
******

Now you should have the list of exapack files selected, in list, ready to be installed, you will just have to press the
**"Install From Exapack Files"** button to proceed with the installation. As follows in this image:

.. Note:: The exapack files are deleted once installed by the addon, this is for space issues
          if you want to keep them (Not Recommended) check the **"Keep Exapack After Install"** box and the files will be kept on the disk.
          But be careful, this means that you will have the weight of the library almost X2

.. image:: _static/_images/installation/install_from_exapack_files.png
    :align: center
    :width: 800
    :alt: Install from exapack files


During the installation process of the .exapack packages, the interface will show the progress of the installed packages
You can also stop the process whenever you want (Just press the button (X) next to the big status bar) in this case,
the installed packages will remain installed.


.. Important:: **I want to emphasize:** All installed packages will remain installed, even if the installation process is interrupted.
               If the installation is resumed, the installation process will resume from where it was interrupted,
               because the addon recognizes the already installed files and skips them.


.. image:: _static/_images/installation/exapack_installation_progress.png
    :align: center
    :width: 800
    :alt: Exapack installation progress


.. Note:: The installation speed depends a lot on the type of disk in use, I have done various tests, and the installation on
          SSD is very fast. I do not recommend the use of an external Mechanical Hard Disk connected via USB only for time issues,
          I noticed that these disks are very slow for this process. But if you do not have time problems and you have patience,
          you can decide to use it.


------------------------------------------------------------------------------------------------------------------------

Step 5
******

When you have completed the entire (or even just in part) installation, the addon will be ready to be used:
In this image we see that this Background is present in 3 different resolutions, 1k, 2k and 4k, the 8k and 16k versions
can be installed via exapack also at a later time (If needed)

.. Image:: _static/_images/installation/addon_ready_01.png
    :align: center
    :width: 600
    :alt: Addon ready 01

.. Note:: The 1k, 2k, 4k, 8k, 16k versions are present in the complete edition. Some versions may not contain all the resolution versions.
          If you want to upgrade to the full version, you only pay the difference

------------------------------------------------------------------------------------------------------------------------


At the end of this process, on your computer, in the indicated path, 2 folders will have been created (3 if you also installed the HDRMAPS expansion)

- **HDRI_MAKER_DEFAULT_LIBRARY** (This folder contains all the files of the HDRi Maker libraries)
- **HDRI_MAKER_USER_LIBRARY** (This folder is an empty folder, and will be used in case you want to save your personal HDRi)

If you also installed the HDRMAPS expansion, then a third folder will also be created and will be named after the expansion.

To manipulate the paths to the libraries, it is enough to go to the HDRi Maker settings and go to the **Libraries** (TAB) section

For more information on this section you can find the chapter :ref:`preferences_library_tab`


.. image:: _static/_images/installation/libraries_manipulation_01.png
    :align: center
    :width: 600
    :alt: Libraries manipulation 01


------------------------------------------------------------------------------------------------------------------------

About Exapack
--------------

As for the libraries, from version 3.0.100 onwards, they will be distributed in the form of exapack packages.
All new packages will be in the form of numbered volumes Here is an example of nomenclature

Default Library
***************

- **HDRiMkr_1k_vol_1.exapack**: Contains files from 1k, previews, and data files
- **HDRiMkr_2k_vol_1.exapack**: Contains files from 2k, previews, and data files
- **HDRiMkr_4k_vol_1.exapack**: Contains files from 4k, previews, and data files
- **HDRiMkr_8k_vol_1.exapack**: Contains files from 8k, previews, and data files
- **HDRiMkr_16k_vol_1.exapack**: Contains files from 16k, previews, and data files

The packages are consecutive, Vol_1, Vol_2, Vol_3, I tried to limit as much as possible the size of the packages,
so that their maximum is around 2GB (Some can reach 2.5GB).
This limit to avoid download and installation problems, since those who have a slower connection, could
encounter timeout problems.

.. Note:: The large size packages like 8k and 16k will have more volumes, because they are much larger.
          The small size packages like 1k and 2k will have less volumes, because they are much smaller.

------------------------------------------------------------------------------------------------------------------------

Expansion Library
*****************

As for the expansions that are always distributed in the form of .exapack, the nomenclature may vary.
For example, the expansions of HDRMaps are distributed without the resolution variant, this because it is a much smaller library.

   .. image:: _static/_images/installation/hdrmaps_exapack_example_01.png
       :align: center
       :width: 300
       :alt: Expansion exapack nomenclature



------------------------------------------------------------------------------------------------------------------------

.. _convert_old_library:

Convert Old Library
-------------------

If you are a user who owns the libraries prior to version 3.0.100, you can convert the libraries without having to download them again.
To do this, you just need to follow these simple steps:

- Install the new HDRi Maker (Uninstall the old one and install the new one) Do not remove the libraries!
- Open the new HDRi Maker
- From the main panel of HDRi Maker, enter the paths to your libraries (Default and User)
- The libraries, if old version, are recognized as such, so a button for conversion will appear


In this image, we see that 2 old version libraries have been connected to the 3.0.100 version. The addon recognizes them automatically
and asks us to convert them.

It will be enough to indicate the paths where you want them to be converted and click on the "Convert" button to start the process.

This process creates a new folder with the new structure of the libraries. In this way, it is not necessary to download
the libraries again that are already present on the computer.

(If you want to avoid this step, you can simply download the libraries again and don't worry about this)


.. image:: _static/_images/installation/convert_old_libraries_01.png
    :align: center
    :width: 300
    :alt: Convert old libraries 01


------------------------------------------------------------------------------------------------------------------------

Move Libraries/Relink
---------------------

If you intend to move the libraries, you must follow these simple steps:

- Find the path of the libraries (Default and User) which usually have the name 'HDRI_MAKER_DEFAULT_LIBRARY' and 'HDRI_MAKER_USER_LIBRARY'
- Copy the folder to the destination disk (For example you can copy it to an external USB disk)
- Connect the USB disk to your destination computer
- Install HDRi Maker on Blender on your destination computer (Do not run the installation of the libraries)
- Open the new HDRi Maker
- Now go to the "Preferences" panel and go to the "Libraries" (TAB) section

.. image:: _static/_images/preferences/preferences_libraries_01.png
    :align: center
    :width: 600
    :alt: Preferences libraries 01


- Enter the paths of the libraries Default **(1)** and User **(2)** that you copied to the USB disk
- If you also copied the Expansion libraries, add an expansion library and indicate the path of the folder **(3)**

.. Attention:: In the library there is a folder named **"._data"** if this is not present
               the program will not recognize the library as valid and it will not be able to be used. If something does not work
               check that the folder is present. (It may be necessary to view hidden files to see it)
               Depending on the operating system in use, make sure to proceed to the display of hidden files if you intend to search for the folders "._data".





------------------------------------------------------------------------------------------------------------------------


Problem with the installation
-----------------------------

Below are some problems that may occur during installation and how to solve them.
This section will be expanded as new problems are reported.


The addon does not install correctly
************************************

- Make sure to:

    - Use an official version of Blender downloaded from the official Blender website: https://www.blender.org/download/
    - Use a version preferably 3.0 or higher
    - Have enough space on the disk (The complete library takes up a lot of space)


------------------------------------------------------------------------------------------------------------------------


Problem with corrupted exapack
******************************

.. image:: _static/_images/installation/broken_exapack_example_01.png
    :align: center
    :width: 600
    :alt: Broken exapack example 01

It can happen that during the download of an exapack, the download is interrupted for one reason or another.
Among the main causes of interruption of the download, there are:

- **The computer shut down unexpectedly**
- **The internet connection was interrupted**
- **The server timeout has been reached** --> To solve this problem, try to download fewer files at the same time

In these cases, the downloaded file may be damaged, and therefore it cannot be installed.
This you can check at the time of the installation of the damaged exapack, so download the damaged exapack again


.. _create_asset_browser:

Create Asset Browser
====================


Here below is indicated the procedure to create the asset browser


.. Note:: To create the asset browser it is necessary that the addon is correctly installed and that at least one library has been installed.
          In addition, make sure you have a version 3.0.110 or higher of HDRi Maker

.. image:: _static/_images/asset_browser/asset_browser_example.png
    :align: center
    :width: 600
    :alt: Asset browser example


To create the asset browser, you must have installed the HDRi Maker libraries.

- **Video Tutorial**

        .. raw:: html

                <a href="https://www.youtube.com/watch?v=3RwC5JV44XQ" target="_blank" rel="noopener noreferrer" title="YouTube video player" style="position:relative;display:inline-block;max-width:100%;width:560px;text-decoration:none;"><img src="_static/_images/youtube/3RwC5JV44XQ.jpg" alt="YouTube video player" style="display:block;width:100%;height:auto;border-radius:6px;"><span style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:68px;height:48px;background:rgba(205,32,31,0.9);border-radius:12px;display:flex;align-items:center;justify-content:center;"><span style="width:0;height:0;border-style:solid;border-width:10px 0 10px 18px;border-color:transparent transparent transparent #ffffff;margin-left:3px;"></span></span></a>


Steps
-----

Procedure:

    1. Open a new Blender project and do not save it
       (This is essential, it is a matter of security not to risk damaging your projects)


    2. Make sure you have installed version 3.0.110 of HDRi Maker or higher



    3. Press the "Open Preferences" button

        .. image:: _static/_images/main_panel/options_button_02.png
            :align: center
            :width: 200
            :alt: Open new project



    4. Go to the "Libraries" tab, If all the libraries have been installed correctly, you should see a situation like this, they will be

        .. image:: _static/_images/asset_browser/create_asset_browser_buttons_01.png
            :align: center
            :width: 600
            :alt: Create asset browser buttons 01



    5. Press the button in the list of buttons in the "Make Asset Browser" box to create the corresponding version also in the asset browser


    6. During the process of Creating the asset browser, it may be necessary to wait a few minutes, you can
       interrupt the process by pressing the "X" button next to the progress bar, this will stop the process,
       but will already make the conversions done up to that moment effective


    7. Restart Blender to make the changes effective


    8. Set the Asset Browser in the Blender screen area:


        .. image:: _static/_images/asset_browser/set_asset_browser_screen_01.png
            :align: center
            :width: 600
            :alt: Set asset browser screen 01


Now in the list of assets you should see the new assets, repeat this operation for all the HDRi Maker libraries

|

From Version 3.0.122 it is possible to delete the assets present in the Asset Browser through the appropriate buttons that
will appear only if the Asset Browser has been created previously.


.. image:: _static/_images/asset_browser/delete_asset_browser_buttons_01.webp
    :align: center
    :width: 600
    :alt: Delete asset browser buttons 01


|


.. Warning:: **Current limitations in Asset Browser:**

             Backgrounds applied via Asset Browser are not automatically applied to the dome.
             What convinced me to do this function is the mere fact of having the possibility to apply only the Backgrounds
             on the fly directly from the Asset Browser. But at the moment I think that the use of HDRi Maker is more complete through its interface (Which already has its own Browser)
             I received many requests regarding the asset browser which led me to create this new feature.
             But at the moment Blender's Asset Browser has some big limitations on the Python side, so many things still can't be done.

             Surely in the future they are planned.

------------------------------------------------------------------------------------------------------------------------


Missing Files during the asset browser creation
---------------------------------------------------

It can happen that during the process of creating the Asset Browser through the buttons present in the options of HDRi Maker
Example: (Only from HDRi Maker version 3.0.113 and higher)

**That a message like this occurs:**


.. image:: _static/_images/asset_browser/asset_browser_creation_mis_list_01.png
    :align: center
    :width: 600
    :alt: Asset browser creation mis list 01


|

In this case the message is useful because during the process of creating the asset browser the HDRi Maker has detected
some missing files from the library, the reasons can be various, among the most common I have been told that some files
have been mistakenly deleted manually (It can happen), among the less common, the cause is still to be understood well.

**What does this message mean?**

There is a list of missing files in this message, in which it is indicated:

- **Background Name:** This is the name of the missing background
- **Version:** This is the version of the background, for example it could be the 1k, 2k, 4k, 8k, 16k version or another name (It's not very important)
- **From:** This is important because it says from which Volume the missing file comes from, so the name of the **volume.exapack**

So in the end, this is very useful to understand which Volume exapack contains that file, so that if you have to
reinstall or download that package again, you will know exactly which one to install.


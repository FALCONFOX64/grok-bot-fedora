# Repack a Cursor Debian package as a Fedora RPM.
# build.sh extracts the .deb and passes _version, _release, and _payload.

%{!?_payload:%{error:Run ./build.sh so the _payload macro is defined}}
%{!?_version:%{error:Run ./build.sh so the _version macro is defined}}
%{!?_release:%{error:Run ./build.sh so the _release macro is defined}}

Name:           cursor
Version:        %{_version}
Release:        %{_release}%{?dist}
Summary:        The AI Code Editor
License:        LicenseRef-Proprietary
URL:            https://cursor.com
ExclusiveArch:  x86_64
Vendor:         Cursor
Packager:       Cursor <hi@cursor.com>

# Same runtime libraries as the Debian Depends line.
# Sonames that rpmbuild can see are also added automatically.
Requires:       ca-certificates
Requires:       alsa-lib
Requires:       atk
Requires:       at-spi2-atk
Requires:       at-spi2-core
Requires:       cairo
Requires:       cups-libs
Requires:       libcurl
Requires:       dbus-libs
Requires:       expat
Requires:       mesa-libgbm
Requires:       glib2
Requires:       gtk3
Requires:       nspr
Requires:       nss
Requires:       pango
Requires:       systemd-libs
Requires:       libX11
Requires:       libxcb
Requires:       libXcomposite
Requires:       libXdamage
Requires:       libXext
Requires:       libXfixes
Requires:       libxkbcommon
Requires:       libxkbfile
Requires:       libXrandr
Requires:       xdg-utils
Requires(post): alternatives
Requires(preun): alternatives
Requires(postun): alternatives

# Debian Recommends: libvulkan1.
Recommends:     vulkan-loader

# Bundled Electron libraries must not become system-wide Provides.
# libffmpeg.so is NEEDED by the main binary and resolved via $ORIGIN.
AutoProv:       no
%global __requires_exclude ^libffmpeg\\.so(\\(.*\\))?$
%global __os_install_post %{nil}
%global debug_package %{nil}

%description
The AI Code Editor.

Repackaged from the Debian package cursor_%{version}-%{_release}_amd64.deb.
Files are installed under /usr/share/cursor, with a /usr/bin/cursor command
and a desktop entry.

%prep
# Payload is already unpacked.

%build
# Prebuilt Electron application. Nothing to compile.

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}
cp -a %{_payload}/. %{buildroot}/
chmod 0755 %{buildroot}/usr/share/cursor/cursor
chmod 0755 %{buildroot}/usr/share/cursor/chrome-sandbox
chmod 0755 %{buildroot}/usr/share/cursor/bin/cursor

%post -p /bin/bash
rm -f /usr/bin/cursor
ln -s /usr/share/cursor/bin/cursor /usr/bin/cursor

if type update-alternatives >/dev/null 2>&1; then
    update-alternatives --install /usr/bin/editor editor /usr/bin/cursor 0 || true
fi

if hash update-desktop-database 2>/dev/null; then
    update-desktop-database || true
fi

if hash update-mime-database 2>/dev/null; then
    update-mime-database /usr/share/mime || true
fi

if command -v apparmor_parser >/dev/null 2>&1; then
    if systemctl is-active --quiet apparmor 2>/dev/null; then
        apparmor_parser -r /etc/apparmor.d/cursor-sandbox 2>/dev/null || true
    fi
fi

%preun -p /bin/bash
if [ "$1" -eq 0 ]; then
    if type update-alternatives >/dev/null 2>&1; then
        update-alternatives --remove editor /usr/bin/cursor || true
    fi
    if command -v apparmor_parser >/dev/null 2>&1; then
        if systemctl is-active --quiet apparmor 2>/dev/null; then
            apparmor_parser -R /etc/apparmor.d/cursor-sandbox 2>/dev/null || true
        fi
    fi
fi

%postun -p /bin/bash
if [ "$1" -eq 0 ]; then
    rm -f /usr/bin/cursor
fi

if hash update-desktop-database 2>/dev/null; then
    update-desktop-database || true
fi

if hash update-mime-database 2>/dev/null; then
    update-mime-database /usr/share/mime || true
fi

%files
/etc/apparmor.d/cursor-sandbox
/etc/sysctl.d/50-cursor.conf
/usr/share/appdata/cursor.appdata.xml
/usr/share/applications/cursor.desktop
/usr/share/applications/cursor-url-handler.desktop
/usr/share/bash-completion/completions/cursor
/usr/share/cursor
/usr/share/mime/packages/cursor-workspace.xml
/usr/share/pixmaps/co.anysphere.cursor.png
%dir /usr/share/zsh/vendor-completions
/usr/share/zsh/vendor-completions/_cursor

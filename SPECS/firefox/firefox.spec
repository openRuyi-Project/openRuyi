# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global toolchain clang
# Firefox configures LTO through mozconfig.
%global _lto_cflags %{nil}
# https://product-details.mozilla.org/1.0/firefox_history_stability_releases.json
%global release_date 2026-12-15

# TODO: Official branding is tricky
# https://www.mozilla.org/en-US/foundation/trademarks/policy/
%bcond official_branding 0

%ifarch x86_64
%bcond pgo 1
%else
%bcond pgo 0
%endif

Name:           firefox
Version:        162.0.1
Release:        %autorelease
Summary:        Free web browser backed by Mozilla
License:        MPL-2.0
URL:            https://www.firefox.com
# https://bugzilla.mozilla.org/show_bug.cgi?id=1863519
VCS:            git:https://github.com/mozilla-firefox/firefox
#!RemoteAsset:  sha256:7fd0dd43adb05edd1bb2b323d5779739fda959b65031ce55d5ddb388a108c76f
Source0:        https://ftp.mozilla.org/pub/firefox/releases/%{version}/source/%{name}-%{version}.source.tar.xz
Source1:        openruyi-mozconfig
# https://www.chromium.org/developers/how-tos/api-keys/
# Note: This key is for openRuyi use ONLY.
# For your own distribution, please get your own set of keys.
Source2:        google-api-key
Source3:        firefox.desktop
Source4:        firefox.js
Source5:        openruyi-distribution.ini
Source6:        firefox.xml

# What if firefox add another language? We should start at 200 - 251
# Open an issue to request another locale.
#!RemoteAsset:  sha256:1c37ee62b7e376775df3ee5336bbec960e2854bf8de2b1b566324256674464d5
Source200:      https://ftp.mozilla.org/pub/firefox/releases/%{version}/linux-x86_64/xpi/en-GB.xpi
#!RemoteAsset:  sha256:bfe4a8ae39bbe0206753cd2c9b65af91a39edbb0e1fcec4d11ddf19b1d11d978
Source202:      https://ftp.mozilla.org/pub/firefox/releases/%{version}/linux-x86_64/xpi/fr.xpi
#!RemoteAsset:  sha256:66c8b8f9047f7970a37774c85672ca934c43c6755930cc5a1a2c2d9d538f671f
Source203:      https://ftp.mozilla.org/pub/firefox/releases/%{version}/linux-x86_64/xpi/zh-CN.xpi
#!RemoteAsset:  sha256:5b0c75523a302acbec7bf74ecc26dc73b4abeed6dfa0e8a618b4ae6d3d6037b1
Source204:      https://ftp.mozilla.org/pub/firefox/releases/%{version}/linux-x86_64/xpi/zh-TW.xpi

BuildRequires:  appstream-glib
BuildRequires:  autoconf
BuildRequires:  cargo >= 1.95.0
BuildRequires:  cbindgen >= 0.29.4
BuildRequires:  clang >= 19.0
BuildRequires:  clang-devel >= 5.0
BuildRequires:  cmake(LLVM)
BuildRequires:  compiler-rt
BuildRequires:  lld
BuildRequires:  llvm
BuildRequires:  llvm-devel
BuildRequires:  make >= 3.81
%ifarch x86_64
BuildRequires:  nasm >= 2.10
%endif
BuildRequires:  nodejs >= 12.22.12
BuildRequires:  pciutils
BuildRequires:  perl-devel
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(aom) >= 3.0.0
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(dav1d) >= 1.2.1
BuildRequires:  pkgconfig(dbus-1) >= 0.60
BuildRequires:  pkgconfig(dbus-glib-1)
BuildRequires:  pkgconfig(dri)
BuildRequires:  pkgconfig(fontconfig) >= 2.7.0
BuildRequires:  pkgconfig(freetype2) >= 9.10.3
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(glib-2.0) >= 2.42
BuildRequires:  pkgconfig(gtk+-3.0) >= 3.14.0
BuildRequires:  pkgconfig(gtk+-wayland-3.0) >= 3.14
BuildRequires:  pkgconfig(icu-i18n) >= 78.1
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(krb5)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libevent)
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libnotify)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libproxy-1.0)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libwebp) >= 1.0.2
BuildRequires:  pkgconfig(libwebpdemux) >= 1.0.2
BuildRequires:  pkgconfig(nspr) >= 4.32
BuildRequires:  pkgconfig(nss) >= 3.134
BuildRequires:  pkgconfig(pango) >= 1.22.0
BuildRequires:  pkgconfig(pixman-1) >= 0.40.0
BuildRequires:  pkgconfig(python3) >= 3.10
BuildRequires:  pkgconfig(readline)
BuildRequires:  pkgconfig(vpx) >= 1.10.0
BuildRequires:  pkgconfig(xkbcommon) >= 0.4.1
# We can't remove this because of desktop_capture_gn:
#    modules/desktop_capture/linux/x11/screen_capturer_x11.h
# This header will include <X11/extensions/Xdamage.h>
BuildRequires:  pkgconfig(xdamage)
BuildRequires:  pkgconfig(xrender)
BuildRequires:  pkgconfig(xt)
BuildRequires:  pkgconfig(zlib) >= 1.2.3
BuildRequires:  rust >= 1.95.0
BuildRequires:  unzip
BuildRequires:  zip
%if %{with pgo}
BuildRequires:  dbus-tools
BuildRequires:  kwin
%endif
BuildRequires:  desktop-file-utils

Requires:       ffmpeg
Requires:       nss%{?_isa} >= 3.134
Recommends:     pciutils%{?_isa}

%patchlist
# Fix Wayland-only builds (Firefox 163); https://bugzilla.mozilla.org/show_bug.cgi?id=2097552
1000-fix-wayland-only-build.patch
# https://bugzilla.mozilla.org/show_bug.cgi?id=1865601
2000-riscv64-enable-gles-rendering.patch
# Downstream RVA23 Rust target selection; https://github.com/openRuyi-Project/openRuyi/pull/582
2001-select-riscv64-rust-target.patch
2002-add-riscv64-support-for-crash-context.patch
2003-enable-crashreporter-for-riscv64.patch
# https://github.com/ggml-org/ggml/pull/1571
# Rebased onto third_party/llama.cpp (ggml-cpu.c is ggml-cpu-c.c there);
# arch/riscv/repack.cpp and llamafile/sgemm.cpp hunks dropped, not vendored.
2004-riscv64-ggml-gate-RVV-code-on-the-target-extension.patch

%description
Mozilla Firefox is a free, open-source web browser developed by
the Mozilla Foundation, focused on user privacy, speed, and
customization.

%package        jsshell
Summary:        SpiderMonkey JavaScript shell

%description    jsshell
Run JavaScript programs with the SpiderMonkey engine used by Firefox.

%prep
%autosetup -p1 -n %{name}-%{version}

%conf
cp %{SOURCE1} .mozconfig
cat >> .mozconfig <<EOF
mk_add_options MOZ_OBJDIR=${PWD@Q}/obj
%ifarch riscv64
%if "%{openruyi_riscv_arch}" == "-march=rva23u64"
export MOZ_RISCV64_RUST_TARGET=riscv64a23-unknown-linux-gnu
%else
export MOZ_RISCV64_RUST_TARGET=riscv64gc-unknown-linux-gnu
%endif
%endif
ac_add_options --prefix=%{_prefix}
ac_add_options --libdir=%{_libdir}
ac_add_options --includedir=%{_includedir}
# Not free anymore... - 251
#ac_add_options --with-google-location-service-api-keyfile=%{SOURCE2}
ac_add_options --with-google-safebrowsing-api-keyfile=%{SOURCE2}
ac_add_options --with-libclang-path=$(llvm-config --libdir)
%if %{with official_branding}
ac_add_options --enable-official-branding
%endif
%if %{with pgo}
ac_add_options MOZ_PGO=1
%endif
EOF

%build
%set_build_flags
export RANLIB=llvm-ranlib
export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=none
# https://firefox-source-docs.mozilla.org/build/buildsystem/pgo.html
%if %{with pgo}
XDG_RUNTIME_DIR=$(mktemp -d)
export XDG_RUNTIME_DIR
trap 'rm -rf -- "$XDG_RUNTIME_DIR"' EXIT
dbus-run-session -- kwin_wayland --virtual \
    --width 1920 --height 1080 --no-lockscreen \
    --exit-with-session './mach build -v'
%else
./mach build -v
%endif

%install
DESTDIR=%{buildroot} make -C obj install

unzip -p obj/dist/jsshell-*.zip js > %{buildroot}%{_bindir}/firefox-js
chmod 0755 %{buildroot}%{_bindir}/firefox-js

install -Dm0644 %{SOURCE3} %{buildroot}%{_datadir}/applications/firefox.desktop

# Install icons
%if %{with official_branding}
for s in 16 22 24 32 48 256; do
    mkdir -p %{buildroot}%{_datadir}/icons/hicolor/${s}x${s}/apps
    cp -p browser/branding/official/default${s}.png \
        %{buildroot}%{_datadir}/icons/hicolor/${s}x${s}/apps/firefox.png
done
%else
for s in 16 22 24 32 48 256; do
    mkdir -p %{buildroot}%{_datadir}/icons/hicolor/${s}x${s}/apps
    cp -p browser/branding/unofficial/default${s}.png \
        %{buildroot}%{_datadir}/icons/hicolor/${s}x${s}/apps/firefox.png
done
%endif

# We use %lang() for langpacks
: > %{name}.lang
for langpack in %{SOURCE200} %{SOURCE202} %{SOURCE203} %{SOURCE204}; do
    language="$(basename "$langpack" .xpi)"
    file="%{_libdir}/firefox/distribution/extensions/langpack-${language}@firefox.mozilla.org.xpi"
    install -Dpm0644 "$langpack" "%{buildroot}$file"
    echo "%%lang(${language//-/_}) $file" >> %{name}.lang
done

# Default config
mkdir -p %{buildroot}%{_libdir}/firefox/browser/defaults/preferences
cp %{SOURCE4} %{buildroot}%{_libdir}/firefox/browser/defaults/preferences

install -Dpm0644 %{SOURCE5} %{buildroot}%{_libdir}/firefox/distribution/distribution.ini

# Install appdata
# https://bugzilla.mozilla.org/show_bug.cgi?id=1071061
# We modify the upstream one here
mkdir -p %{buildroot}%{_datadir}/metainfo
sed -e "s/__VERSION__/%{version}/" \
    -e "s/__DATE__/%{release_date}/" \
    %{SOURCE6} > %{buildroot}%{_datadir}/metainfo/firefox.appdata.xml

# Install license file
install -Dpm0644 LICENSE %{buildroot}%{_libdir}/firefox

# Directory for system extensions
mkdir -p %{buildroot}%{_datadir}/mozilla/extensions/\{ec8030f7-c20a-464f-9b0e-13a3a9e97384\}
mkdir -p %{buildroot}%{_libdir}/mozilla/extensions/\{ec8030f7-c20a-464f-9b0e-13a3a9e97384\}

# Use system dictionaries instead of the bundled dictionary.
rm -rf %{buildroot}%{_libdir}/firefox/dictionaries

# Delete unwanted files
rm -f %{buildroot}%{_libdir}/firefox/update-settings.ini
rm -f %{buildroot}%{_libdir}/firefox/removed-files

%check
%ifarch riscv64
# Test JS and Wasm halfword atomics without Zbb.
%{__python3} js/src/jit-test/jit_test.py -j 1 --no-progress \
    %{buildroot}%{_bindir}/firefox-js \
    atomics/bug1983499.js wasm/atomic.js
%endif

%files -f %{name}.lang
%license %{_libdir}/firefox/LICENSE
%dir %{_datadir}/mozilla/extensions/*
%dir %{_libdir}/mozilla/extensions/*
%{_bindir}/firefox
%{_libdir}/firefox/application.ini
%{_libdir}/firefox/browser
%{_libdir}/firefox/crashreporter
%{_libdir}/firefox/crashhelper
%{_libdir}/firefox/defaults/pref/channel-prefs.js
%{_libdir}/firefox/dependentlibs.list
%dir %{_libdir}/firefox/distribution
%dir %{_libdir}/firefox/distribution/extensions
%{_libdir}/firefox/distribution/distribution.ini
%{_libdir}/firefox/firefox
%{_libdir}/firefox/firefox-bin
%{_libdir}/firefox/fonts/TwemojiMozilla.ttf
%{_libdir}/firefox/gfxtest
%{_libdir}/firefox/gmp-clearkey
%{_libdir}/firefox/omni.ja
%{_libdir}/firefox/pingsender
%{_libdir}/firefox/platform.ini
%{_libdir}/firefox/*.so
%{_datadir}/applications/firefox.desktop
%{_datadir}/icons/hicolor/16x16/apps/firefox.png
%{_datadir}/icons/hicolor/22x22/apps/firefox.png
%{_datadir}/icons/hicolor/24x24/apps/firefox.png
%{_datadir}/icons/hicolor/256x256/apps/firefox.png
%{_datadir}/icons/hicolor/32x32/apps/firefox.png
%{_datadir}/icons/hicolor/48x48/apps/firefox.png
%{_datadir}/metainfo/firefox.appdata.xml

%files jsshell
%license LICENSE
%{_bindir}/firefox-js

%changelog
%autochangelog

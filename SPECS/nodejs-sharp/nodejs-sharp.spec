# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-sharp
Version:        0.35.5
Release:        %autorelease
Summary:        High performance Node.js image processing, the fastest module to resize JPEG, PNG, WebP, GIF, AVIF and TIFF images
License:        Apache-2.0
URL:            https://github.com/lovell/sharp
VCS:            git:https://github.com/lovell/sharp.git
#!RemoteAsset:  sha256:ea38fb930d7c4c0f568b36fd89f1bc689151fc9b7b09a0683c6c1f1b7c1fee85
Source0:        https://registry.npmjs.org/sharp/-/sharp-0.35.5.tgz
Provides:       npm(sharp) = 0.35.5
ExclusiveArch:  x86_64 riscv64

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@img/colour) = 1.1.0
BuildRequires:  npm(detect-libc) = 2.1.2
BuildRequires:  npm(semver) = 7.8.6
Requires:       npm(@img/colour) = 1.1.0
Requires:       npm(detect-libc) = 2.1.2
Requires:       npm(semver) = 7.8.6

%ifarch x86_64
BuildRequires:  npm(@img/sharp-linux-x64) = 0.35.5
BuildRequires:  npm(@img/sharp-libvips-linux-x64) = 1.3.4
Requires:       npm(@img/sharp-linux-x64) = 0.35.5
Requires:       npm(@img/sharp-libvips-linux-x64) = 1.3.4
%endif

%ifarch riscv64
BuildRequires:  npm(@img/sharp-linux-riscv64) = 0.35.5
BuildRequires:  npm(@img/sharp-libvips-linux-riscv64) = 1.3.4
Requires:       npm(@img/sharp-linux-riscv64) = 0.35.5
Requires:       npm(@img/sharp-libvips-linux-riscv64) = 1.3.4
%endif

%description
High performance Node.js image processing, the fastest module to resize JPEG, PNG, WebP, GIF, AVIF and TIFF images

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/sharp/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/sharp/package.json

%files
%{_prefix}/lib/node_modules/sharp

%changelog
%autochangelog

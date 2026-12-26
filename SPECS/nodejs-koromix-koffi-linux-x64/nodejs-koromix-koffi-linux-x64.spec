# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-koromix-koffi-linux-x64
Version:        3.1.1
Release:        %autorelease
Summary:        Fast and easy-to-use dynamic C FFI for Node.js on x86_64
License:        MIT
URL:            https://koffi.dev/
VCS:            git:https://github.com/Koromix/koffi.git
#!RemoteAsset:  sha256:0b4038a46282a354aab77d6d05059ac8a8fccb0dfd231b4c18acb8623953d1fe
Source0:        https://registry.npmjs.org/@koromix/koffi-linux-x64/-/koffi-linux-x64-3.1.1.tgz
Provides:       npm(@koromix/koffi-linux-x64) = 3.1.1
ExclusiveArch:  x86_64

BuildRequires:  nodejs
Requires:       nodejs

%description
Fast and easy-to-use dynamic C FFI for Node.js on x86_64

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@koromix
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@koromix/koffi-linux-x64/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@koromix/koffi-linux-x64/package.json

%files
%{_prefix}/lib/node_modules/@koromix/koffi-linux-x64

%changelog
%autochangelog

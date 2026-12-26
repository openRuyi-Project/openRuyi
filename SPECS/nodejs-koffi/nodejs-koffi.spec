# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-koffi
Version:        3.1.1
Release:        %autorelease
Summary:        Fast and easy-to-use dynamic C FFI (foreign function interface) for Node.js
License:        MIT
URL:            https://github.com/Koromix/koffi
VCS:            git:https://github.com/Koromix/koffi.git
#!RemoteAsset:  sha256:211ae5a745d6f1f1f6add96d291ae5ee76a3e4d0ad076e5356e7e58d58dd571f
Source0:        https://registry.npmjs.org/koffi/-/koffi-3.1.1.tgz
Provides:       npm(koffi) = 3.1.1
ExclusiveArch:  x86_64 riscv64

BuildRequires:  nodejs
Requires:       nodejs

%ifarch x86_64
BuildRequires:  npm(@koromix/koffi-linux-x64) = 3.1.1
Requires:       npm(@koromix/koffi-linux-x64) = 3.1.1
%endif

%ifarch riscv64
BuildRequires:  npm(@koromix/koffi-linux-riscv64) = 3.1.1
Requires:       npm(@koromix/koffi-linux-riscv64) = 3.1.1
%endif

%description
Fast and easy-to-use dynamic C FFI (foreign function interface) for Node.js

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/koffi/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/koffi/package.json

%files
%{_prefix}/lib/node_modules/koffi

%changelog
%autochangelog

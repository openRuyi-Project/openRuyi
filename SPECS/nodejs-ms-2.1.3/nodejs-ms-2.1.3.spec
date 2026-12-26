# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-ms-2.1.3
Version:        2.1.3
Release:        %autorelease
Summary:        Tiny millisecond conversion utility
License:        MIT
URL:            vercel/ms
VCS:            git:vercel/ms.git
#!RemoteAsset:  sha256:73a11069da8af1648ea3b5691001faf982490de1998738e7a1ee3baf8f642da4
Source0:        https://registry.npmjs.org/ms/-/ms-2.1.3.tgz
Provides:       npm(ms) = 2.1.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Tiny millisecond conversion utility

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/ms-2.1.3/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/ms-2.1.3/package.json

%files
%{_prefix}/lib/node_modules/ms-2.1.3

%changelog
%autochangelog

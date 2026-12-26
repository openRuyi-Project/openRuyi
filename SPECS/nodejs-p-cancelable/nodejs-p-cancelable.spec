# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-p-cancelable
Version:        4.0.1
Release:        %autorelease
Summary:        Create a promise that can be canceled
License:        MIT
URL:            sindresorhus/p-cancelable
VCS:            git:sindresorhus/p-cancelable.git
#!RemoteAsset:  sha256:6277a6f2bda507e0147df8c0ca11c059ffe75e79530d291089e32c06311007d0
Source0:        https://registry.npmjs.org/p-cancelable/-/p-cancelable-4.0.1.tgz
Provides:       npm(p-cancelable) = 4.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Create a promise that can be canceled

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/p-cancelable/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/p-cancelable/package.json

%files
%{_prefix}/lib/node_modules/p-cancelable

%changelog
%autochangelog

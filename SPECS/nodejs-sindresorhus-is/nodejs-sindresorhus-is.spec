# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-sindresorhus-is
Version:        7.2.0
Release:        %autorelease
Summary:        Type check values
License:        MIT
URL:            sindresorhus/is
VCS:            git:sindresorhus/is.git
#!RemoteAsset:  sha256:172ee9fb69bcb0066481897ef1564cddc4c7008ebe0b5b3746b49f0529724c7a
Source0:        https://registry.npmjs.org/@sindresorhus/is/-/is-7.2.0.tgz
Provides:       npm(@sindresorhus/is) = 7.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Type check values

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@sindresorhus
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@sindresorhus/is/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@sindresorhus/is/package.json

%files
%{_prefix}/lib/node_modules/@sindresorhus/is

%changelog
%autochangelog

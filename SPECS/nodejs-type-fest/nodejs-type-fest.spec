# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-type-fest
Version:        4.41.0
Release:        %autorelease
Summary:        A collection of essential TypeScript types
License:        (MIT OR CC0-1.0)
URL:            sindresorhus/type-fest
VCS:            git:sindresorhus/type-fest.git
#!RemoteAsset:  sha256:d0db78852b6333bde944fc4b92b239d9711ed382b3465b7f300ff9774d4f6344
Source0:        https://registry.npmjs.org/type-fest/-/type-fest-4.41.0.tgz
Provides:       npm(type-fest) = 4.41.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A collection of essential TypeScript types

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/type-fest/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/type-fest/package.json

%files
%{_prefix}/lib/node_modules/type-fest

%changelog
%autochangelog

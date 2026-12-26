# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-ee-first
Version:        1.1.1
Release:        %autorelease
Summary:        return the first event in a set of ee/event pairs
License:        MIT
URL:            jonathanong/ee-first
VCS:            git:jonathanong/ee-first.git
#!RemoteAsset:  sha256:a6d75965509e0a8e630ec5239bc627dcbc4b74ef101eae3392a306c0bb924602
Source0:        https://registry.npmjs.org/ee-first/-/ee-first-1.1.1.tgz
Provides:       npm(ee-first) = 1.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
return the first event in a set of ee/event pairs

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/ee-first/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/ee-first/package.json

%files
%{_prefix}/lib/node_modules/ee-first

%changelog
%autochangelog

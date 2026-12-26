# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-fflate
Version:        0.8.2
Release:        %autorelease
Summary:        High performance (de)compression in an 8kB package
License:        MIT
URL:            https://github.com/101arrowz/fflate
VCS:            git:https://github.com/101arrowz/fflate.git
#!RemoteAsset:  sha256:8aa9d2ec3bd831900c43be2a8eef2dbe54bd8332f149906736c43383986253a8
Source0:        https://registry.npmjs.org/fflate/-/fflate-0.8.2.tgz
Provides:       npm(fflate) = 0.8.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
High performance (de)compression in an 8kB package

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/fflate/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/fflate/package.json

%files
%{_prefix}/lib/node_modules/fflate

%changelog
%autochangelog

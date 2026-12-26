# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-yauzl
Version:        3.4.0
Release:        %autorelease
Summary:        yet another unzip library for node
License:        MIT
URL:            https://github.com/thejoshwolfe/yauzl
VCS:            git:https://github.com/thejoshwolfe/yauzl.git
#!RemoteAsset:  sha256:53acedbe16e1735bd838c24d22e2891dc781368557c3da6fb2da05a6c28ad4b4
Source0:        https://registry.npmjs.org/yauzl/-/yauzl-3.4.0.tgz
Provides:       npm(yauzl) = 3.4.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(pend) = 1.2.0
Requires:       npm(pend) = 1.2.0

%description
yet another unzip library for node

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/yauzl/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/yauzl/package.json

%files
%{_prefix}/lib/node_modules/yauzl

%changelog
%autochangelog

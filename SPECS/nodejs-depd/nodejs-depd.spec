# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-depd
Version:        2.0.0
Release:        %autorelease
Summary:        Deprecate all the things
License:        MIT
URL:            dougwilson/nodejs-depd
VCS:            git:dougwilson/nodejs-depd.git
#!RemoteAsset:  sha256:c56bb71f4aca8cfa8bad24cc3de2cff0c5ebb801f25d84ec92a4e95bd5f16b0e
Source0:        https://registry.npmjs.org/depd/-/depd-2.0.0.tgz
Provides:       npm(depd) = 2.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Deprecate all the things

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/depd/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/depd/package.json

%files
%{_prefix}/lib/node_modules/depd

%changelog
%autochangelog

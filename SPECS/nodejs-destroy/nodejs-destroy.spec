# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-destroy
Version:        1.2.0
Release:        %autorelease
Summary:        destroy a stream if possible
License:        MIT
URL:            stream-utils/destroy
VCS:            git:stream-utils/destroy.git
#!RemoteAsset:  sha256:907151b4c3e03f1b90d2bb3e69fab8464a43f9d802171eaefe90474726c549f2
Source0:        https://registry.npmjs.org/destroy/-/destroy-1.2.0.tgz
Provides:       npm(destroy) = 1.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
destroy a stream if possible

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/destroy/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/destroy/package.json

%files
%{_prefix}/lib/node_modules/destroy

%changelog
%autochangelog

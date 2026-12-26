# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-directory-picker-browse
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        In-app directory browsing surface: provider of the `directory.browser.web` Component Factory, rendering the host's listing and creation primitives
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:1db8df904f8688ae8b44b460fd4849b1dda587c79249c16f8ceb6a47a3845803
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-directory-picker-browse/-/dsh-client-ui-directory-picker-browse-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-directory-picker-browse) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
In-app directory browsing surface: provider of the `directory.browser.web` Component Factory, rendering the host's listing and creation primitives

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-directory-picker-browse/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-directory-picker-browse/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-directory-picker-browse

%changelog
%autochangelog

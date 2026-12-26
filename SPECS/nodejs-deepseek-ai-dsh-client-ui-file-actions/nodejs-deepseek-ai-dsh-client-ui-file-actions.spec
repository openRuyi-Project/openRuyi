# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-file-actions
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Original-file saving and image clipboard actions for Web and Desktop
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a686c93155af2ea747fcf07e47cb480b6a20fb8c59cc48be2c34f6afbf380089
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-file-actions/-/dsh-client-ui-file-actions-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-file-actions) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Original-file saving and image clipboard actions for Web and Desktop

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-file-actions/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-file-actions/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-file-actions

%changelog
%autochangelog

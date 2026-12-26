# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-attachment
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Dynamic attachment presentation plugin for conversation input, message-image, and trajectory image slots
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:7b0803cb15a8dfdee8fdfe4eebffe9b07a43b1ba1c82c68b39e1f7b41b4c3029
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-attachment/-/dsh-client-ui-attachment-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-attachment) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Dynamic attachment presentation plugin for conversation input, message-image, and trajectory image slots

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-attachment/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-attachment/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-attachment

%changelog
%autochangelog
